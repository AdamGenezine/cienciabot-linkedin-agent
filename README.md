# CienciaBot

Agente de IA que produz posts de LinkedIn sobre estatística, machine learning e IA, do tema ao visual pronto para publicar. Feito com [Claude Code](https://claude.com/claude-code), usando subagentes, skills e memória em arquivo.

Ele pesquisa o tema, registra as fontes, escreve o texto em português, gera infográfico, carrossel e animação com identidade visual própria e deixa tudo em rascunho. Roda no computador ou na nuvem, inclusive com pedidos feitos pelo celular. **Nada é publicado sem aprovação humana.**

<p align="center">
  <img src="posts/2026-12-06-correlacao-causalidade/infografico.png" width="420" alt="Infográfico do post 'Correlação não é causalidade'">
</p>

## O que ele entrega por post

| Item | Arquivo | Quando |
|------|---------|--------|
| Texto do post (PT-BR) | `post.md` | sempre |
| Fontes com URL e data de acesso | `fontes.md` | sempre |
| Roteiro do visual | `roteiro.md` | sempre |
| Infográfico 1080×1350 | `infografico.png` | sempre |
| Animação que explica o mecanismo | `animacao.mp4` / `.gif` | quando o movimento ajuda a entender |
| Carrossel 1080×1350 por página | `carrossel.pdf` | quando o tema pede passo a passo |
| Metadados e status | `meta.yaml` | sempre (`draft` → `approved` → `published`) |

Exemplos prontos em [`posts/`](posts/):

- [Correlação não é causalidade](posts/2026-12-06-correlacao-causalidade/): três perguntas antes de concluir "X causa Y", com animação de um confundidor em dados simulados.
- [Ridge, Lasso e Elastic Net](posts/2026-12-06-ridge-lasso-elastic-net/): regularização como "imposto" sobre os pesos, com a animação dos coeficientes encolhendo.

## Como funciona

```
pauteiro ──► backlog.md ──► revisão humana (aprova a pauta)
(conceitos)   ([sugestão])                │
                                          ▼
                           post-writer (pesquisa e texto)
                           → fontes.md + post.md + roteiro.md + meta.yaml (draft)
                                          │
                                          ▼
                           visual-designer + skill design-cienciabot
                           (templates Jinja2 → Playwright → PNG / PDF / MP4)
                                          │
                                          ▼
                           revisão humana ──► approved ──► publicação
```

Cada parte tem um papel separado:

- **[`CLAUDE.md`](CLAUDE.md)**: as regras do projeto. Público, tom de voz, frases proibidas ("cara de IA"), pilares de conteúdo, rigor factual, fluxo de status.
- **[`MEMORY.md`](MEMORY.md)**: memória de longo prazo. Preferências e decisões do autor, registradas pelo agente quando aparecem na conversa (ex.: "não quer fundo escuro", "marcador de lista: 1️⃣ 2️⃣ 3️⃣").
- **[`.claude/agents/pauteiro.md`](.claude/agents/pauteiro.md)**: subagente de pautas. Sugere 5 pautas por rodada de **compartilhamento de conhecimento**: conceitos de estatística, ML e IA que geram insight (paradoxos, erros comuns, "por que isso funciona"), não notícias. Procura onde as pessoas se confundem, confirma a explicação em boas fontes e usa acontecimentos atuais só como gancho, em rodízio entre os pilares. Roda sob demanda ou toda semana na nuvem.
- **[`.claude/agents/post-writer.md`](.claude/agents/post-writer.md)**: subagente de texto. Propõe ângulos, pesquisa fontes primárias, escreve e roda um checklist (limite de caracteres contado por script, fatos com fonte, nenhuma frase proibida).
- **[`.claude/agents/visual-designer.md`](.claude/agents/visual-designer.md)**: subagente visual. Gera os visuais a partir do roteiro e confere tamanho, legibilidade e rodapé abrindo as imagens.
- **[`.claude/skills/design-cienciabot/`](.claude/skills/design-cienciabot/SKILL.md)**: a identidade visual em forma de skill. Estilo editorial, fundo de papel, uma única cor de destaque por pilar.
- **[`backlog.md`](backlog.md)**: pautas. Sugestões do agente entram marcadas como `[sugestão]` e só viram post depois de aprovadas.

### Regras que o agente segue

- **Rigor factual:** todo número ou afirmação tem fonte verificável em `fontes.md`. Sem fonte, a frase sai do post. Contas e dados de animação são conferidos com script (ex.: a correlação de 0,99 do exemplo de coincidência foi recalculada a partir dos dados publicados).
- **Dados simulados são avisados:** a animação do confundidor usa dados sintéticos com seed fixa e mostra o selo "dados simulados · ilustração" o tempo todo.
- **Aprovação humana:** só posts com `status: approved` podem ser agendados ou publicados.

## Stack

- **Python 3.12**
- **Jinja2 + HTML/CSS** para os templates, com cores, fontes e medidas só em [`templates/tema.css`](templates/tema.css)
- **Playwright** (Microsoft Edge) para renderizar PNG, PDF e os quadros da animação
- **ffmpeg** para montar MP4 e GIF
- **numpy** para os dados das animações

## Como rodar

```bash
pip install -r requirements.txt
# navegador: Edge no Windows; em Linux/macOS, CHROME_PATH ou `playwright install chromium`
# ffmpeg: PATH, variável FFMPEG ou o pacote imageio-ffmpeg (já no requirements)

# renderizar os visuais de um post a partir do seu visual.toml
PYTHONPATH=src python -m cienciabot.render posts/2026-12-06-correlacao-causalidade

# só uma parte
PYTHONPATH=src python -m cienciabot.render posts/2026-12-06-correlacao-causalidade --so infografico

# prévia simulando o feed do LinkedIn
PYTHONPATH=src python -m cienciabot.preview posts/2026-12-06-correlacao-causalidade
```

Sem ideia do que postar? Peça *"me dá pautas"* e o `pauteiro` entra. Para produzir um post, peça, por exemplo: *"escreve um post sobre o paradoxo de Simpson"*. O `post-writer` e o `visual-designer` são chamados a partir daí.

## Rodando na nuvem (e pelo celular)

O agente também roda no [Claude Code na web](https://claude.ai/code), o que permite pedir um post pelo app do Claude no celular, com o computador desligado.

1. Em claude.ai/code, conecte a conta do GitHub e escolha este repositório.
2. Use um ambiente com acesso à rede **Limited** e "Allow package managers" (o padrão). Só o PyPI é necessário.
3. Peça o post. Ao abrir a sessão, o hook `SessionStart` roda [`scripts/setup-nuvem.sh`](scripts/setup-nuvem.sh) e instala as dependências.
4. O agente entrega o rascunho numa branch com PR. O texto completo vai na descrição e os visuais ficam nos arquivos do PR, para revisar pelo celular.

O que torna isso possível:
- o render usa o Chrome que já vem na máquina da nuvem (`CHROME_PATH`) e o ffmpeg do pacote `imageio-ffmpeg`;
- as fontes e o KaTeX ficam no repositório ([`templates/vendor/`](templates/vendor/)) e são servidos localmente durante o render, sem depender de CDN. Para atualizar: `python scripts/baixar_assets.py`.

## Estrutura

```
CienciaBot/
├── CLAUDE.md              # regras do projeto
├── MEMORY.md              # preferências e decisões do autor
├── backlog.md             # pautas
├── cienciabot.toml        # assinatura do rodapé
├── .claude/
│   ├── agents/            # subagentes: post-writer, visual-designer
│   └── skills/            # skill de identidade visual
├── templates/             # tema.css + templates Jinja2 (infográfico, carrossel, animações)
├── scripts/               # baixar_assets.py (fontes e KaTeX), setup-nuvem.sh
├── src/cienciabot/        # render.py (PNG/PDF/MP4/GIF), preview.py
└── posts/AAAA-MM-DD-slug/ # um post por pasta: texto, fontes, roteiro, visuais, meta.yaml
```

## Status

- [x] Pesquisa, texto e visuais gerados pelos subagentes, com checklist de rigor
- [x] Repositório versionado no GitHub
- [x] Rodando na nuvem: Claude Code na web e pelo app do celular, com o ambiente preparado automaticamente
- [x] Fontes e KaTeX no próprio repositório, sem depender de CDN
- [x] Pauteiro: sugestões de pauta sob demanda e semanais na nuvem
- [ ] Geração de rascunhos agendada na nuvem (2 a 3 por semana, a partir do backlog)

**Publicação:** é feita pelo próprio LinkedIn, no navegador. O agente preenche o post aprovado, a mídia é anexada à mão e o post é publicado ou agendado com o agendador nativo do LinkedIn, sempre com confirmação humana. A integração com a API do LinkedIn ficou fora do escopo.

## Autor

**Adam Genezine**, cientista de dados · [linkedin.com/in/adam-genezine](https://www.linkedin.com/in/adam-genezine)
