"""Monta o vídeo único do post: infográfico parado -> zoom no card 01 -> animação.

Uso (na raiz do projeto):
    python posts/2026-12-06-correlacao-causalidade/montar_video.py

Linha do tempo (30 fps, 1080x1350):
    0,0-5,0 s   infografico.png parado (quadro 0 = capa no feed)
    5,0-6,0 s   zoom ease-in-out até o card 01 (confundidor)
    6,0-6,3 s   card 01 ampliado, parado
    6,0-6,3 s   crossfade de 0,3 s para o início de animacao.mp4 (que abre do papel vazio)
    6,0-17,0 s  animacao.mp4 inteira (11 s)
    17,0-17,8 s último quadro da animação congelado

Para o zoom ficar nítido, o infográfico é re-renderizado a 3x (mesmo template,
visual.toml e tema.css, só device_scale_factor=3) numa pasta temporária. O trecho
parado usa o próprio infografico.png. Nenhum arquivo existente do post é alterado;
saem só animacao-completa.mp4 e, se couber em ~8 MB, animacao-completa.gif.
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

import numpy as np
from PIL import Image

POST = Path(__file__).resolve().parent
RAIZ = POST.parents[1]
sys.path.insert(0, str(RAIZ / "src"))
from cienciabot import render as R  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

W, H, FPS = 1080, 1350, 30
ESCALA_HI = 3
T_PARADO, T_ZOOM, T_SEGURA, T_FADE, T_FINAL = 5.0, 1.0, 0.3, 0.3, 0.8
# Card 01 medido no PNG (fundo do card vs. papel): x 72-529, y 258-746.
CARD01 = (72, 258, 530, 747)
MARGEM = 21  # px de papel em volta do card no fim do zoom (coordenadas do PNG)


def render_infografico_hi(destino: Path) -> Path:
    """Mesmo HTML de render_infografico, capturado com device_scale_factor=3."""
    visual = tomllib.loads((POST / "visual.toml").read_text(encoding="utf-8"))
    cfg = visual["infografico"]
    ctx = {k: v for k, v in cfg.items() if k not in ("template", "saida")}
    ctx.setdefault("insight", "")
    for c in ctx["cards"]:
        for k in ("svg", "svg_base", "formula", "nota"):
            c.setdefault(k, "")
    html = R.montar_html(cfg["template"], {**ctx, "pilar": visual["pilar"], **R.ler_assinatura(None, None)})
    with sync_playwright() as pw:
        import os
        browser = pw.chromium.launch(channel=os.environ.get("CIENCIABOT_BROWSER_CHANNEL", "msedge"))
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=ESCALA_HI)
        page.set_content(html, wait_until="networkidle")
        page.wait_for_function("window.__pronto === true", timeout=30000)
        page.evaluate("fs => Promise.all(fs.map(f => document.fonts.load(f)))", R.FONTES_ESPERADAS)
        faltando = page.evaluate("fs => fs.filter(f => !document.fonts.check(f))", R.FONTES_ESPERADAS)
        if faltando:
            raise SystemExit(f"Fontes do tema não carregaram: {faltando}")
        page.screenshot(path=str(destino), clip={"x": 0, "y": 0, "width": W, "height": H})
        browser.close()
    return destino


def ease(t: float) -> float:  # ease-in-out cúbico
    return 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2


def caixa_alvo() -> tuple[float, float, float, float]:
    x0, y0, x1, y1 = CARD01
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    w = (x1 - x0) + 2 * MARGEM
    h = w * H / W
    return cx - w / 2, cy - h / 2, w, h


def quadros_intro(png: Image.Image, hi: Image.Image):
    """Gera (bytes RGB) dos quadros do trecho do infográfico."""
    s = hi.width / W
    bx, by, bw, _ = caixa_alvo()
    z1 = bw / W                                  # largura final / largura total
    px, py = bx / (1 - z1), by / (1 - z1)        # ponto fixo do zoom (homotetia)
    parado = png.convert("RGB").tobytes()
    for _ in range(round(T_PARADO * FPS)):
        yield parado
    n = round(T_ZOOM * FPS)
    ultimo = None
    for i in range(1, n + 1):
        z = z1 ** ease(i / n)                    # escala interpolada em log (velocidade uniforme)
        x0, y0 = px * (1 - z), py * (1 - z)
        box = (x0 * s, y0 * s, (x0 + W * z) * s, (y0 + H * z) * s)
        ultimo = hi.resize((W, H), Image.LANCZOS, box=box).convert("RGB").tobytes()
        yield ultimo
    for _ in range(round(T_SEGURA * FPS)):
        yield ultimo


def main() -> None:
    ffmpeg = R.achar_ffmpeg()
    png = Image.open(POST / "infografico.png")
    assert png.size == (W, H), png.size
    saida = POST / "animacao-completa.mp4"
    with tempfile.TemporaryDirectory() as tmp:
        hi = Image.open(render_infografico_hi(Path(tmp) / "infografico@3x.png"))
        hi.load()
        # Confere que o render 3x tem o mesmo layout do PNG publicado.
        dif = np.abs(np.asarray(hi.resize((W, H), Image.LANCZOS).convert("L"), float)
                     - np.asarray(png.convert("L"), float)).mean()
        print(f"[conferência] diferença média render 3x vs infografico.png: {dif:.2f} níveis")
        if dif > 3:
            raise SystemExit("O render 3x não bate com infografico.png; re-renderize o infográfico antes.")

        dur_intro = T_PARADO + T_ZOOM + T_SEGURA
        offset = dur_intro - T_FADE
        filtro = (
            "[0:v]fps=30,settb=1/30,format=yuv444p[a];"
            f"[1:v]fps=30,settb=1/30,format=yuv444p,tpad=stop_mode=clone:stop_duration={T_FINAL}[b];"
            f"[a][b]xfade=transition=fade:duration={T_FADE}:offset={offset},format=yuv420p[v]"
        )
        cmd = [ffmpeg, "-y", "-loglevel", "error",
               "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-framerate", str(FPS), "-i", "-",
               "-i", str(POST / "animacao.mp4"),
               "-filter_complex", filtro, "-map", "[v]", "-an",
               "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "slow",
               "-r", str(FPS), "-movflags", "+faststart", str(saida)]
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for q in quadros_intro(png, hi):
            proc.stdin.write(q)
        proc.stdin.close()
        if proc.wait() != 0:
            raise SystemExit("ffmpeg falhou.")
    print(f"[video] {saida} ({saida.stat().st_size / 1024:.0f} KB)")

    gif = POST / "animacao-completa.gif"
    filtro_gif = ("fps=15,split[a][b];[a]palettegen=max_colors=64:stats_mode=diff[p];"
                  "[b][p]paletteuse=dither=none:diff_mode=rectangle")
    subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-i", str(saida), "-vf", filtro_gif, "-loop", "0", str(gif)],
                   check=True)
    tam = gif.stat().st_size
    if tam > R.GIF_MAX_BYTES:
        gif.unlink()
        print(f"[gif] descartado: {tam / 1024 / 1024:.1f} MB > 8 MB")
    else:
        print(f"[gif] {gif} ({tam / 1024 / 1024:.2f} MB)")


if __name__ == "__main__":
    main()
