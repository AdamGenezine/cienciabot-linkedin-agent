"""Renderiza os visuais de um post (infográfico PNG, carrossel PDF e animação MP4/GIF).

Uso (na raiz do projeto):
    python -m cienciabot.render posts/AAAA-MM-DD-slug            # tudo
    python -m cienciabot.render posts/AAAA-MM-DD-slug --so infografico
    python -m cienciabot.render posts/AAAA-MM-DD-slug --so carrossel --pasta-previas <pasta>
    python -m cienciabot.render posts/AAAA-MM-DD-slug --so animacao
(com PYTHONPATH=src, ou instalando o pacote)

O conteúdo vem de <post>/visual.toml; o layout, de templates/*.html.j2; cores,
fontes e medidas, só de templates/tema.css (embutido no HTML na hora do render).
A assinatura do rodapé vem de cienciabot.toml [assinatura] (ou --nome/--handle).

Navegador: Microsoft Edge no Windows e Chromium do Playwright nos demais
sistemas; troque com a variável CIENCIABOT_BROWSER_CHANNEL. Fontes e KaTeX vêm
de templates/vendor/ (python scripts/baixar_assets.py), sem depender da rede. ffmpeg: variável FFMPEG, depois PATH,
depois a instalação do winget.
"""

from __future__ import annotations

import argparse
import csv
import glob
import json
import os
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path
from urllib.parse import unquote

from jinja2 import Environment, FileSystemLoader, StrictUndefined
from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parents[2]
TEMPLATES = RAIZ / "templates"
LARGURA, ALTURA = 1080, 1350
GIF_MAX_BYTES = 8 * 1024 * 1024
FONTES_ESPERADAS = ["700 72px Fraunces", "400 24px Inter", "600 24px Inter", "500 20px 'IBM Plex Mono'"]


# ---------------------------------------------------------------- utilidades
def achar_ffmpeg() -> str:
    candidatos = [os.environ.get("FFMPEG"), shutil.which("ffmpeg")]
    local = os.environ.get("LOCALAPPDATA")
    if local:
        candidatos += sorted(glob.glob(os.path.join(
            local, "Microsoft", "WinGet", "Packages", "Gyan.FFmpeg*", "*", "bin", "ffmpeg.exe")), reverse=True)
    for c in candidatos:
        if c and Path(c).exists():
            return c
    try:  # binário estático do pacote imageio-ffmpeg (requirements.txt), útil na nuvem
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        pass
    raise SystemExit("ffmpeg não encontrado. Defina a variável FFMPEG com o caminho do executável.")


def ler_assinatura(nome: str | None, handle: str | None) -> dict:
    cfg = {"nome": "{{NOME}}", "handle": "{{HANDLE}}"}
    arq = RAIZ / "cienciabot.toml"
    if arq.exists():
        cfg.update(tomllib.loads(arq.read_text(encoding="utf-8")).get("assinatura", {}))
    if nome:
        cfg["nome"] = nome
    if handle:
        cfg["handle"] = handle
    return cfg


def montar_html(template: str, contexto: dict) -> str:
    env = Environment(loader=FileSystemLoader(TEMPLATES), undefined=StrictUndefined, autoescape=True)
    tema = (TEMPLATES / "tema.css").read_text(encoding="utf-8")
    return env.get_template(template).render(tema_css=tema, **contexto)


def abrir_navegador(pw):
    """Navegador do render.
    - CIENCIABOT_BROWSER_CHANNEL definido: usa esse canal ("msedge", "chrome").
    - Windows: Microsoft Edge (padrão do projeto).
    - CHROME_PATH definido (ex.: Claude Code na nuvem, que já traz o Chrome): usa esse executável.
    - Senão: Chromium baixado pelo Playwright (playwright install chromium)."""
    canal = os.environ.get("CIENCIABOT_BROWSER_CHANNEL", "msedge" if os.name == "nt" else "")
    if canal:
        return pw.chromium.launch(channel=canal)
    chrome = os.environ.get("CHROME_PATH")
    if chrome and Path(chrome).exists():
        return pw.chromium.launch(executable_path=chrome)
    return pw.chromium.launch()


def usar_assets_locais(page) -> None:
    """Responde aos pedidos de fontes (Google Fonts) e KaTeX com as cópias de templates/vendor/,
    para o render não depender desses servidores. Pedidos fora do manifesto seguem para a rede.
    Para atualizar as cópias: python scripts/baixar_assets.py"""
    manifesto_arq = TEMPLATES / "vendor" / "manifest.json"
    if not manifesto_arq.exists():
        return
    manifesto = {unquote(url): item
                 for url, item in json.loads(manifesto_arq.read_text(encoding="utf-8")).items()}

    def responder(route):
        item = manifesto.get(unquote(route.request.url))
        if item is None:
            route.continue_()
            return
        route.fulfill(status=200, body=(TEMPLATES / "vendor" / item["arquivo"]).read_bytes(),
                      headers={"Content-Type": item["tipo"], "Access-Control-Allow-Origin": "*"})

    page.route("**/*", responder)


def abrir_pagina(pw, html: str, debug_html: Path | None = None):
    browser = abrir_navegador(pw)
    page = browser.new_page(viewport={"width": LARGURA, "height": ALTURA}, device_scale_factor=1)
    usar_assets_locais(page)
    if debug_html:
        debug_html.write_text(html, encoding="utf-8")
    page.set_content(html, wait_until="networkidle")
    page.wait_for_function("window.__pronto === true", timeout=30000)
    page.evaluate("fs => Promise.all(fs.map(f => document.fonts.load(f)))", FONTES_ESPERADAS)
    faltando = page.evaluate("fs => fs.filter(f => !document.fonts.check(f))", FONTES_ESPERADAS)
    if faltando:
        browser.close()
        raise SystemExit(f"Fontes do tema não carregaram: {faltando}. Rode python scripts/baixar_assets.py ou verifique a rede.")
    return browser, page


# Checagens automáticas de layout: texto menor que o mínimo e elementos que vazam.
JS_CHECAGEM = r"""
(minPx) => {
  const problemas = [];
  const vistos = new Set();
  for (const e of document.querySelectorAll('body *')) {
    const temTexto = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.replace(/[\u200b\s]/g, ''));
    if (!temTexto || e.closest('.katex-mathml')) continue;
    const fs = parseFloat(getComputedStyle(e).fontSize);
    if (fs < minPx - 0.5 && e.closest('svg') === null) {
      const k = 'fonte:' + e.textContent.trim().slice(0, 20) + ':' + fs.toFixed(1);
      if (!vistos.has(k)) { vistos.add(k); problemas.push(k); }
    }
  }
  for (const c of document.querySelectorAll('.card, .painel, .canvas')) {
    const r = c.getBoundingClientRect();
    if (c.scrollHeight > c.clientHeight + 1 || c.scrollWidth > c.clientWidth + 1)
      problemas.push('vaza dentro de ' + c.className + ': ' + (c.textContent.trim().slice(0, 30)));
    for (const f of c.querySelectorAll('*')) {
      const q = f.getBoundingClientRect();
      if (q.width === 0 || f.closest('.katex-mathml')) continue;
      if (q.right > r.right + 1 || q.bottom > r.bottom + 1 || q.left < r.left - 1)
        { problemas.push('sai de ' + c.className + ': ' + f.tagName + ' ' + (f.textContent||'').trim().slice(0, 25)); break; }
    }
  }
  if (document.querySelector('.katex-error')) problemas.push('erro KaTeX');
  return problemas;
}
"""


def checar(page) -> list[str]:
    min_px = page.evaluate("parseFloat(getComputedStyle(document.body).getPropertyValue('--t-rotulo'))")
    return page.evaluate(JS_CHECAGEM, min_px)


# ---------------------------------------------------------------- infográfico
def render_infografico(post: Path, visual: dict, assinatura: dict, debug: bool) -> Path:
    cfg = visual["infografico"]
    saida = post / cfg["saida"]
    ctx = {k: v for k, v in cfg.items() if k not in ("template", "saida")}
    ctx.setdefault("insight", "")
    for c in ctx["cards"]:
        for k in ("svg", "svg_base", "formula", "nota"):
            c.setdefault(k, "")
    html = montar_html(cfg["template"], {**ctx, "pilar": visual["pilar"], **assinatura})
    with sync_playwright() as pw:
        browser, page = abrir_pagina(pw, html, post / "_infografico.html" if debug else None)
        problemas = checar(page)
        page.screenshot(path=str(saida), clip={"x": 0, "y": 0, "width": LARGURA, "height": ALTURA})
        browser.close()
    print(f"[infografico] {saida} ({saida.stat().st_size / 1024:.0f} KB)")
    for p in problemas:
        print("  ! " + p)
    return saida


# ---------------------------------------------------------------- carrossel
def render_carrossel(post: Path, visual: dict, assinatura: dict, debug: bool, pasta_previas: Path | None) -> Path:
    """PDF com uma página por slide. Página = 1080x1350 pt (15 x 18,75 in), conteúdo de
    1080x1350 px ampliado em 4/3 (Chromium imprime a 96 px/in), mantendo texto vetorial."""
    cfg = visual["carrossel"]
    saida = post / cfg["saida"]
    ctx = {k: v for k, v in cfg.items() if k not in ("template", "saida")}
    html = montar_html(cfg["template"], {**ctx, "pilar": visual["pilar"], **assinatura})
    with sync_playwright() as pw:
        browser, page = abrir_pagina(pw, html, post / "_carrossel.html" if debug else None)
        problemas = checar(page)
        slides = page.query_selector_all(".slide")
        if pasta_previas:
            pasta_previas.mkdir(parents=True, exist_ok=True)
            for i, s in enumerate(slides, 1):
                s.screenshot(path=str(pasta_previas / f"slide_{i:02d}.png"))
        page.emulate_media(media="screen")
        page.pdf(path=str(saida), width="15in", height="18.75in", scale=4 / 3, print_background=True,
                 margin={"top": "0", "right": "0", "bottom": "0", "left": "0"})
        browser.close()
    print(f"[carrossel] {saida} ({len(slides)} slides, {saida.stat().st_size / 1024:.0f} KB)")
    for p in problemas:
        print("  ! " + p)
    return saida


# ---------------------------------------------------------------- animação
def ler_csv_colunas(arq: Path) -> dict[str, list]:
    """CSV genérico -> {coluna: [valores]}; números viram float, o resto fica texto."""
    cols: dict[str, list] = {}
    with arq.open(encoding="utf-8") as f:
        for linha in csv.DictReader(f):
            for k, v in linha.items():
                try:
                    v = float(v)
                except ValueError:
                    pass
                cols.setdefault(k, []).append(v)
    return cols


def ler_caminhos(arq: Path, nomes: list[str]) -> dict:
    dados: dict[str, dict[str, list[float]]] = {}
    with arq.open(encoding="utf-8") as f:
        for linha in csv.DictReader(f):
            m = dados.setdefault(linha["modelo"], {"alpha": [], **{v: [] for v in nomes}})
            m["alpha"].append(float(linha["alpha"]))
            for v in nomes:
                m[v].append(float(linha[v]))
    return dados


def render_animacao(post: Path, visual: dict, assinatura: dict, debug: bool, quadros_teste: list[float],
                    pasta_quadros: Path) -> Path:
    cfg = visual["animacao"]
    if "vars_reais" in cfg:  # caminho dos coeficientes (formato modelo/alpha/x1...)
        dados = ler_caminhos(post / cfg["dados"], cfg["vars_reais"] + cfg["vars_ruido"])
    else:                    # qualquer outro CSV: colunas
        dados = ler_csv_colunas(post / cfg["dados"])
    ctx = {k: v for k, v in cfg.items() if k not in ("template", "saida", "gif", "dados", "fps")}
    html = montar_html(cfg["template"], {**ctx, "dados": dados, "pilar": visual["pilar"], **assinatura})
    fps, dur = int(cfg["fps"]), float(cfg["duracao"])
    saida = post / cfg["saida"]
    ffmpeg = achar_ffmpeg()

    with sync_playwright() as pw:
        browser, page = abrir_pagina(pw, html, post / "_animacao.html" if debug else None)
        problemas = checar(page)
        for t in quadros_teste:  # quadros soltos para conferência visual
            page.evaluate(f"renderFrame({t})")
            page.screenshot(path=str(pasta_quadros / f"quadro_{t:04.1f}s.png"))
        cmd = [ffmpeg, "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(fps), "-c:v", "png",
               "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "slow",
               "-movflags", "+faststart", str(saida)]
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for i in range(round(dur * fps)):
            page.evaluate(f"renderFrame({i / fps})")
            proc.stdin.write(page.screenshot(type="png"))
        proc.stdin.close()
        if proc.wait() != 0:
            raise SystemExit("ffmpeg falhou ao gerar o MP4.")
        browser.close()
    print(f"[animacao] {saida} ({saida.stat().st_size / 1024:.0f} KB)")
    for p in problemas:
        print("  ! " + p)

    if cfg.get("gif"):
        gif = post / cfg["gif"]
        filtro = "fps=15,split[a][b];[a]palettegen=max_colors=64:stats_mode=diff[p];[b][p]paletteuse=dither=none:diff_mode=rectangle"
        subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-i", str(saida), "-vf", filtro, "-loop", "0", str(gif)],
                       check=True)
        tam = gif.stat().st_size
        if tam > GIF_MAX_BYTES:
            gif.unlink()
            print(f"[gif] descartado: {tam / 1024 / 1024:.1f} MB > 8 MB")
        else:
            print(f"[gif] {gif} ({tam / 1024 / 1024:.2f} MB)")
    return saida


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("post", type=Path, help="pasta do post (contém visual.toml)")
    ap.add_argument("--so", choices=["infografico", "carrossel", "animacao"], help="renderiza só um entregável")
    ap.add_argument("--pasta-previas", type=Path, default=None, help="onde salvar um PNG por slide do carrossel")
    ap.add_argument("--nome")
    ap.add_argument("--handle")
    ap.add_argument("--debug", action="store_true", help="salva o HTML gerado na pasta do post")
    ap.add_argument("--pasta-quadros", type=Path, default=None, help="onde salvar os quadros de conferência")
    ap.add_argument("--quadros", default="", help="instantes (s) para salvar PNGs de conferência, ex.: 0.5,4,9.5")
    a = ap.parse_args(argv)

    post = a.post.resolve()
    visual = tomllib.loads((post / "visual.toml").read_text(encoding="utf-8"))
    assinatura = ler_assinatura(a.nome, a.handle)
    quadros = [float(x) for x in a.quadros.split(",") if x.strip()]
    if a.so in (None, "infografico") and "infografico" in visual:
        render_infografico(post, visual, assinatura, a.debug)
    if a.so in (None, "carrossel") and "carrossel" in visual:
        render_carrossel(post, visual, assinatura, a.debug, a.pasta_previas)
    if a.so in (None, "animacao") and "animacao" in visual:
        render_animacao(post, visual, assinatura, a.debug, quadros, a.pasta_quadros or post)


if __name__ == "__main__":
    sys.exit(main())
