"""Baixa para templates/vendor/ as fontes (Google Fonts) e o KaTeX usados pelos templates.

Com isso o render funciona sem acesso a esses servidores (ex.: ambiente na nuvem):
render.py intercepta os pedidos para essas URLs e responde com os arquivos locais,
guiado por templates/vendor/manifest.json. Os templates continuam apontando para
as URLs originais, então nada muda neles.

Uso (na raiz do projeto, com internet): python scripts/baixar_assets.py
Rode de novo se mudar a URL das fontes em tema.css ou a versão do KaTeX.
"""

from __future__ import annotations

import hashlib
import json
import re
import urllib.request
from pathlib import Path
from urllib.parse import urljoin

RAIZ = Path(__file__).resolve().parents[1]
TEMPLATES = RAIZ / "templates"
VENDOR = TEMPLATES / "vendor"
UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36")  # faz o Google Fonts servir woff2


def baixar(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def nome_local(url: str, sufixo: str) -> str:
    return hashlib.sha1(url.encode()).hexdigest()[:16] + sufixo


def urls_externas() -> list[str]:
    """Todas as URLs http(s) de CSS/JS citadas no tema e nos templates."""
    achadas: set[str] = set()
    for arq in list(TEMPLATES.glob("*.css")) + list(TEMPLATES.glob("*.j2")) + list(TEMPLATES.glob("*.html")):
        texto = arq.read_text(encoding="utf-8")
        achadas.update(re.findall(r'@import url\("(https://[^"]+)"\)', texto))
        achadas.update(re.findall(r'<(?:link|script)[^>]+(?:href|src)="(https://[^"]+)"', texto))
    return sorted(achadas)


def main() -> None:
    VENDOR.mkdir(parents=True, exist_ok=True)
    manifesto: dict[str, dict] = {}

    def guardar(url: str, dados: bytes, tipo: str, sufixo: str) -> None:
        nome = nome_local(url, sufixo)
        (VENDOR / nome).write_bytes(dados)
        manifesto[url] = {"arquivo": nome, "tipo": tipo}
        print(f"  {len(dados):>8} B  {url}")

    for url in urls_externas():
        dados = baixar(url)
        if url.endswith(".js"):
            guardar(url, dados, "application/javascript", ".js")
            continue
        guardar(url, dados, "text/css", ".css")
        # fontes citadas pelo CSS (Google Fonts: absolutas; KaTeX: relativas a fonts/)
        for ref in re.findall(r"url\(([^)]+)\)", dados.decode("utf-8")):
            ref = ref.strip("'\"")
            if not ref.endswith(".woff2"):
                continue  # o Chromium usa woff2; woff/ttf ficam de fora
            absoluta = urljoin(url, ref)
            if absoluta not in manifesto:
                guardar(absoluta, baixar(absoluta), "font/woff2", ".woff2")

    (VENDOR / "manifest.json").write_text(json.dumps(manifesto, indent=2, ensure_ascii=False) + "\n",
                                          encoding="utf-8")
    total = sum((VENDOR / m["arquivo"]).stat().st_size for m in manifesto.values())
    print(f"{len(manifesto)} arquivos, {total / 1024:.0f} KB em {VENDOR.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
