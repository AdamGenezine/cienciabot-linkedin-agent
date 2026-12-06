#!/usr/bin/env bash
# Prepara o ambiente do Claude Code na nuvem (claude.ai/code) para rodar o CienciaBot.
# Chamado pelo hook SessionStart de .claude/settings.json; no computador local não faz nada.
#
# O que a nuvem já traz: Ubuntu, Python com pip e o Chrome (variável CHROME_PATH).
# O que este script põe: as dependências Python (inclui ffmpeg via imageio-ffmpeg).
# Fontes e KaTeX já estão no repositório (templates/vendor/), então o render não
# precisa de acesso à rede além do PyPI.
set -euo pipefail

[ "${CLAUDE_CODE_REMOTE:-}" = "true" ] || exit 0

cd "${CLAUDE_PROJECT_DIR:-$(dirname "$0")/..}"

PY="${PYTHON:-python3}"
"$PY" -m pip install -q -r requirements.txt \
  || "$PY" -m pip install -q --break-system-packages -r requirements.txt

# Deixa o pacote do projeto importável nas próximas chamadas (python -m cienciabot.render ...)
if [ -n "${CLAUDE_ENV_FILE:-}" ]; then
  echo "export PYTHONPATH=\"$PWD/src\${PYTHONPATH:+:\$PYTHONPATH}\"" >> "$CLAUDE_ENV_FILE"
fi

echo "CienciaBot: ambiente da nuvem pronto (Chrome: ${CHROME_PATH:-não encontrado})"
