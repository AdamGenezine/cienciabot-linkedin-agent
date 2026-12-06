# Memória do CienciaBot

Preferências, opiniões e decisões do usuário que os agentes devem lembrar sempre. O CLAUDE.md diz **o que** fazer; este arquivo guarda **o gosto e o porquê** por trás das escolhas.

**Como manter:**
- Uma linha por item, com data (AAAA-MM-DD) e, quando houver, o porquê.
- Registre só o que o usuário disse ou aprovou. Não registre suposições.
- Se uma opinião nova contradiz uma antiga, atualize o item (não acumule versões).
- Quando uma regra daqui virar regra fixa no CLAUDE.md ou numa skill, apague daqui.

## Preferências de texto

- 2026-12-06 · Posts **só em português**. A versão bilíngue (PT + EN) foi descartada.
- 2026-12-06 · Marcador de itens numerados no texto: **emoji de número (1️⃣ 2️⃣ 3️⃣)**, aprovado. Testou e rejeitou 👉 (estranho) e a seta `→ 1.` (não ficou legal no LinkedIn).
- 2026-12-06 · Linguagem natural e palatável: quem não é da área precisa entender. Prefere isso a um texto muito técnico.

- 2026-12-06 · **Perfil de compartilhamento de conhecimento, não de notícia.** Não quer virar um perfil que replica reportagem ("empresa X lançou Y"). Quer conceitos de estatística, ML e IA explicados de forma estruturada que gerem insight e façam pensar; o modelo é o post de correlação × causalidade. Notícia só como gancho de um conceito (gostou da pauta Enem/TRI; recusou MoE do Ergo, benchmark do Ergo, DuckDB no Athena e CellGemma).

## Preferências visuais

- 2026-12-06 · **Não quer fundo escuro.** Gostou das versões escuras no início, mas concluiu que não combinam com o LinkedIn.
- 2026-12-06 · **Não quer branco puro**, que achou frio demais. O fundo de papel/creme resolveu isso.
- 2026-12-06 · **Não gosta de duas cores de destaque no mesmo post.** Diferencie com tom, traço ou rótulo, nunca com uma segunda cor.
- 2026-12-06 · Gosta da linha **editorial** (título serifado, papel, cards numerados), mais do que da linha "tech minimalista" que escolheu primeiro.
- 2026-12-06 · Cores aprovadas: verde-esmeralda e azul-petróleo. Também foi na direção de verde, laranja e azul; o laranja (terracota/queimado) ficou como alternativa não usada.
- 2026-12-06 · Referência favorita: o grid "Machine Learning, 12 termos" (cards limpos com mini-animação em cada um). Também gosta de cheat sheets densos e diagramas de fluxo animados.
- 2026-12-06 · Animações: gosta de **mecanismo em ação** e de **fluxo nas setas**. "Destaque sequencial" não foi escolhido.

- 2026-12-06 · Quer **infográfico e animação juntos** no post. Como o LinkedIn aceita só imagens ou um único vídeo por post, a solução aprovada foi um **vídeo único**: infográfico parado ~5 s como capa → zoom no card relacionado → animação, terminando pausada (ver `montar_video.py` do post de correlação × causalidade).
- 2026-12-06 · Para publicar no LinkedIn, **prefere GIF a MP4**: acha o loop sem controles mais natural, mesmo sabendo que o MP4 é mais leve e pausável. Continue gerando o GIF (abaixo de ~8 MB).

## Como o usuário gosta de trabalhar

- 2026-12-06 · Para decisões visuais, prefere **ver opções renderizadas** e escolher, em vez de descrever o que quer. Mudar de ideia depois de ver mais opções é normal: mostre alternativas sem resistência.
- 2026-12-06 · Gosta de entrevistas curtas com opções sugeridas antes de construir algo novo.
- 2026-12-06 · Prefere agentes separados por trabalho (texto e visual), cada um focado.
- 2026-12-06 · Arquivos de instrução (agentes, skills) em português.
- 2026-12-06 · **No fim de todo post pronto**, além de salvar na pasta, mostrar a prévia **dentro do próprio chat**, como no LinkedIn: o texto completo do `post.md` na mensagem final e, logo abaixo, a imagem (`infografico.png`) enviada na conversa. Não basta gerar um arquivo para ele abrir; o `previa-linkedin.html` (`python -m cienciabot.preview`) é só um extra opcional.

## Decisões de projeto

- 2026-12-06 · Criado o agente **pauteiro** porque o usuário costuma ficar sem ideias. Decisões: 5 pautas por rodada, rodízio **equilibrado** entre os 4 pilares, roda **só sob demanda** (a tarefa semanal na nuvem foi desativada a pedido dele em 2026-12-06: não quer execução recorrente). Quer começar a postar mais sobre IA, mas sem desequilibrar o rodízio.

- 2026-12-06 · Projeto versionado no GitHub, repositório **público** `cienciabot-linkedin-agent` (vitrine de portfólio de agentes de IA). Imagens de referência de terceiros ficam em `referencias/`, fora do Git.
- 2026-12-06 · Commits separados, mas **sem exagero**: em geral **um commit por entrega** (o pedido dele), e no máximo 2 ou 3 quando misturar coisas bem diferentes (ex.: código e conteúdo de post). Não separar docs, memória e backlog em commits próprios. Nunca tudo de vários pedidos num commit só. **Sem coautor do Claude Code** (sem linha `Co-Authored-By`).
- 2026-12-06 · **Desistiu da LinkedIn API** (erro ao criar a Página exigida pelo app de desenvolvedor). Publicação fica pelo navegador, com o agendador nativo do LinkedIn e confirmação dele.
- 2026-12-06 · Quer **pedir posts pelo celular**: escolheu o Claude Code na nuvem (claude.ai/code) em vez de Remote Control. Próximo passo possível: geração agendada de rascunhos.

## Pendências

