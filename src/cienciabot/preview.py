"""Gera uma prévia do post simulando o feed do LinkedIn (texto em cima, visual embaixo).

Uso (na raiz do projeto):
    python -m cienciabot.preview posts/AAAA-MM-DD-slug
(com PYTHONPATH=src, ou instalando o pacote)

Saída: <post>/previa-linkedin.html, um arquivo só (imagem e vídeo embutidos em
base64), para abrir no navegador ou no painel do app. É só uma simulação visual
para revisão: o corte do "...ver mais" é aproximado e varia entre celular e desktop.
"""

from __future__ import annotations

import argparse
import base64
import html
import re
import tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
CORTE_VER_MAIS = 210  # caracteres aproximados antes do "...ver mais" (desktop)


def ler_assinatura() -> dict:
    cfg = {"nome": "{{NOME}}", "handle": "{{HANDLE}}"}
    arq = RAIZ / "cienciabot.toml"
    if arq.exists():
        cfg.update(tomllib.loads(arq.read_text(encoding="utf-8")).get("assinatura", {}))
    return cfg


def b64(caminho: Path) -> str:
    return base64.b64encode(caminho.read_bytes()).decode("ascii")


def formatar(texto: str) -> str:
    """Escapa o texto e pinta hashtags como no feed. Quebras de linha ficam por conta do CSS."""
    esc = html.escape(texto)
    return re.sub(r"(#\w+)", r'<span class="tag">\1</span>', esc)


def iniciais(nome: str) -> str:
    partes = [p for p in re.split(r"\s+", nome.strip()) if p and p[0].isalpha()]
    return "".join(p[0] for p in partes[:2]).upper() or "?"


def gerar(pasta: Path) -> Path:
    texto = (pasta / "post.md").read_text(encoding="utf-8").strip()
    ass = ler_assinatura()

    # corta no fim de palavra perto do limite, como o feed faz
    if len(texto) > CORTE_VER_MAIS:
        corte = texto.rfind(" ", 0, CORTE_VER_MAIS)
        curto, resto = texto[: corte if corte > 0 else CORTE_VER_MAIS], True
    else:
        curto, resto = texto, False

    png = pasta / "infografico.png"
    mp4 = pasta / "animacao.mp4"
    midias = []
    if png.exists():
        midias.append(("Infográfico", f'<img src="data:image/png;base64,{b64(png)}" alt="Infográfico do post">'))
    if mp4.exists():
        midias.append(("Animação", f'<video src="data:video/mp4;base64,{b64(mp4)}" autoplay loop muted playsinline controls></video>'))

    abas = "".join(
        f'<button class="aba{" ativa" if i == 0 else ""}" data-i="{i}">{rotulo}</button>'
        for i, (rotulo, _) in enumerate(midias)
    )
    paineis = "".join(
        f'<div class="midia{" ativa" if i == 0 else ""}" data-i="{i}">{conteudo}</div>'
        for i, (_, conteudo) in enumerate(midias)
    )

    pagina = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Prévia · {html.escape(pasta.name)}</title>
<style>
  body {{ margin:0; background:#f4f2ee; font-family:-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif; color:#191919; }}
  .topo {{ max-width:555px; margin:16px auto 8px; font-size:13px; color:#666; display:flex; gap:8px; align-items:center; flex-wrap:wrap; }}
  .topo .aviso {{ flex:1; }}
  .aba {{ border:1px solid #bbb; background:#fff; border-radius:16px; padding:4px 12px; font-size:13px; cursor:pointer; }}
  .aba.ativa {{ background:#191919; color:#fff; border-color:#191919; }}
  .card {{ max-width:555px; margin:0 auto 32px; background:#fff; border-radius:8px; box-shadow:0 0 0 1px rgba(0,0,0,.08); overflow:hidden; }}
  .cab {{ display:flex; gap:8px; padding:12px 16px 0; }}
  .avatar {{ width:48px; height:48px; border-radius:50%; background:#5e5e5e; color:#fff; display:grid; place-items:center; font-weight:600; flex:none; }}
  .nome {{ font-weight:600; font-size:14px; }}
  .sub {{ font-size:12px; color:#666; line-height:1.35; }}
  .texto {{ padding:8px 16px 8px; font-size:14px; line-height:1.43; white-space:pre-wrap; overflow-wrap:anywhere; }}
  .mais {{ color:#666; cursor:pointer; font-weight:600; }}
  .tag {{ color:#0a66c2; font-weight:600; }}
  .midia {{ display:none; }} .midia.ativa {{ display:block; }}
  .midia img, .midia video {{ display:block; width:100%; height:auto; }}
  .contagem {{ font-size:12px; color:#666; padding:8px 16px; border-bottom:1px solid #e8e8e8; }}
  .acoes {{ display:flex; justify-content:space-around; padding:4px 8px; }}
  .acoes span {{ font-size:14px; font-weight:600; color:#666; padding:10px 8px; }}
</style></head><body>
<div class="topo">
  <span class="aviso">Simulação para revisão · corte do "ver mais" aproximado ({CORTE_VER_MAIS} caracteres) · {len(texto)} caracteres no total</span>
  {abas}
</div>
<div class="card">
  <div class="cab">
    <div class="avatar">{html.escape(iniciais(ass["nome"]))}</div>
    <div><div class="nome">{html.escape(ass["nome"])}</div>
      <div class="sub">Cientista de dados<br>Agora · 🌐</div></div>
  </div>
  <div class="texto" id="texto"><span id="curto">{formatar(curto)}{'<span class="mais" id="vermais">…ver mais</span>' if resto else ''}</span><span id="longo" hidden>{formatar(texto)}</span></div>
  {paineis}
  <div class="contagem">👍 0 · 0 comentários</div>
  <div class="acoes"><span>Gostei</span><span>Comentar</span><span>Compartilhar</span><span>Enviar</span></div>
</div>
<script>
  const vm = document.getElementById('vermais');
  if (vm) vm.onclick = () => {{ document.getElementById('curto').hidden = true; document.getElementById('longo').hidden = false; }};
  document.querySelectorAll('.aba').forEach(b => b.onclick = () => {{
    document.querySelectorAll('.aba,.midia').forEach(e => e.classList.toggle('ativa', e.dataset.i === b.dataset.i));
  }});
</script>
</body></html>"""

    saida = pasta / "previa-linkedin.html"
    saida.write_text(pagina, encoding="utf-8")
    return saida


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("pasta", type=Path, help="pasta do post (posts/AAAA-MM-DD-slug)")
    args = ap.parse_args()
    pasta = args.pasta if args.pasta.is_absolute() else (Path.cwd() / args.pasta)
    saida = gerar(pasta.resolve())
    print(f"[previa] {saida} ({saida.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
