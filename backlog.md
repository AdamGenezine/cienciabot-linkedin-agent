# Backlog de pautas

Pautas aprovadas pelo usuário e sugestões do agente. Sugestões do agente levam `[sugestão]` e só viram post depois de aprovadas.

## Em produção

- [aprovada pelo usuário 2026-12-06] Ridge, Lasso e Elastic Net ("Quando a reta exagera") · pilar ML · status: draft (rascunho em `posts/2026-12-06-ridge-lasso-elastic-net/`)

- [aprovada pelo usuário 2026-12-06] "Correlação não é causalidade, mas então o que é?": confundidor, causalidade reversa e coincidência, com 3 perguntas antes de concluir "X causa Y" · pilar Estatística · status: em produção (`posts/2026-12-06-correlacao-causalidade/`)

## Ideias

- [aprovada pelo usuário 2026-12-06] "Linear não quer dizer reta": simples, múltipla e polinomial (linear nos pesos) · pilar Estatística · ângulo A não escolhido, possível post de sequência
- [sugestão] "Mapa dos tipos de regressão linear": cheat sheet com 6 tipos (inclui robusta/Huber e quantílica) · pilar Estatística · ângulo C não escolhido

## Sugestões do pauteiro · 2026-12-06

- [recusada pelo usuário 2026-12-06: tema de notícia/lançamento, não de conhecimento] "1,1 trilhão de parâmetros, mas só 5% trabalham por palavra" · pilar IA/LLMs/Agentes
  - Por que agora: a Amazon lançou o Ergo, modelo mixture-of-experts com 1,1 trilhão de parâmetros, 55 bilhões ativos por token e 8 de 256 especialistas ligados por vez; três dias depois a Alibaba soltou o Qwen4-35B-A3B, com 35B no total e 3B ativos (https://huggingface.co/Amazon-FMR/Ergo, 2026-12-01; https://huggingface.co/Qwen/Qwen4-35B-A3B, 2026-12-04)
  - Gancho: Um modelo de 1,1 trilhão de parâmetros que, a cada palavra, usa só uma fração deles. Como isso funciona e por que todo mundo está fazendo igual?
  - Ideia central: num mixture-of-experts, um "roteador" escolhe poucos especialistas para cada token, então o modelo guarda muito conhecimento mas gasta pouco cálculo por palavra.
  - Formato: animação de tokens chegando ao roteador e acendendo só 8 especialistas de uma grade de 256 (fluxo nas setas)
  - Fontes: https://huggingface.co/Amazon-FMR/Ergo ; https://www.aboutamazon.com/amazon-ergo ; https://huggingface.co/Qwen/Qwen4-35B-A3B

- [recusada pelo usuário 2026-12-06: tema de notícia/lançamento, não de conhecimento] "Quem escolhe a prova escolhe o campeão: como ler uma tabela de benchmark" · pilar Machine Learning
  - Por que agora: no anúncio do Ergo, a Amazon diz que ele é o primeiro entre os modelos abertos dos EUA nos 7 testes de código que reportou, mas 3 deles são testes internos (FMR-Bench) e, em 3 dos 4 públicos, o Kimi K3.1 Pro marca mais na mesma tabela (https://huggingface.co/Amazon-FMR/Ergo, 2026-12-01)
  - Gancho: O modelo venceu todas as provas que a própria empresa aplicou. Nas provas públicas, a história muda.
  - Ideia central: antes de confiar num "primeiro lugar", pergunte quem fez o conjunto de teste, se ele ficou fora do treino (e quem consegue conferir isso) e quais provas ficaram de fora da tabela.
  - Formato: carrossel com 4 perguntas para ler qualquer benchmark (prova de casa × prova pública, contaminação do teste, escolha das métricas, "até X%" de melhor caso), usando a tabela do Ergo como exemplo
  - Fontes: https://huggingface.co/Amazon-FMR/Ergo ; https://www.aboutamazon.com/amazon-ergo ; https://arxiv.org/abs/2602.12413

- [sugestão] "Por que acertar mais questões não garante nota maior no Enem" · pilar Estatística · **a preferida do usuário entre as 5** (ângulo de conceito: TRI)
  - Por que agora: o Inep liberou em 27/11 o resultado dos pedidos de reaplicação do Enem 2026, com provas em 15 e 16 de dezembro, e quem fizer a reaplicação recebe uma prova diferente que precisa dar nota comparável; o resultado individual sai em 18/01/2027 (https://agenciagov.ebc.com.br/noticias/202611/enem-2026-resultados-dos-pedidos-de-reaplicacao-estao-disponiveis, 2026-11-27). Tema perene (Teoria de Resposta ao Item) com gancho atual explícito.
  - Gancho: Duas pessoas acertam 30 questões e tiram notas diferentes. Erro do sistema? Não, é estatística.
  - Ideia central: a TRI estima a habilidade a partir de quais questões você acertou (dificuldade, discriminação e chance de chute de cada item), e é isso que permite comparar notas de provas diferentes.
  - Formato: animação da curva característica do item (probabilidade de acerto × habilidade) mudando com os 3 parâmetros, mais um card com dois candidatos de 30 acertos
  - Fontes: https://agenciagov.ebc.com.br/noticias/202611/enem-2026-resultados-dos-pedidos-de-reaplicacao-estao-disponiveis ; https://www.folhape.com.br/noticias/gabarito-oficial-do-enem-2026-e-divulgado-uma-questao-e-anulada/524929/ (na produção, buscar o guia oficial do Inep "Entenda a sua nota no Enem")

- [recusada pelo usuário 2026-12-06: tema de notícia/lançamento, não de conhecimento] "DuckDB: o SQL que roda no seu notebook agora roda na nuvem da AWS" · pilar Ferramentas & carreira
  - Por que agora: a AWS abriu em preview o Amazon Athena powered by DuckDB, que roda consultas SQL do DuckDB sobre dados no S3 sem servidor e permite prototipar no DuckDB local e escalar no Athena (https://docs.aws.amazon.com/athena/latest/ug/use-duckdb.html, 2026-12-01)
  - Gancho: O banco de dados que cabe dentro de um notebook acaba de virar motor de um serviço de nuvem da AWS. O que ele tem de diferente?
  - Ideia central: o DuckDB é um banco analítico embutido (roda dentro do seu processo Python, sem servidor) e colunar, por isso lê só as colunas que a consulta pede; dá para analisar Parquet/CSV grandes com SQL direto do notebook.
  - Formato: carrossel passo a passo (pandas × DuckDB na mesma pergunta; leitura por linha × por coluna; do notebook ao Athena), com um infográfico de "linha × coluna"
  - Fontes: https://docs.aws.amazon.com/athena/latest/ug/use-duckdb.html ; https://aboutamazon.com/news/aws/amazon-athena-duckdb-faster-analytics-queries ; https://duckdb.org/2026/10/21/announcing-duckdb-200

- [recusada pelo usuário 2026-12-06: tema de notícia/lançamento, não de conhecimento] "Uma IA que lê células como se fossem frases" · pilar IA/LLMs/Agentes
  - Por que agora: o Google DeepMind lançou o CellGemma, modelo aberto (Apache 2.0) baseado no Gemma 4 que representa cada célula como uma "frase" de genes ativos e prevê como ela reage a remédios e edições genéticas (https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/, 2026-12-01)
  - Gancho: E se, em vez de palavras, um modelo de linguagem lesse genes? A ideia é menos estranha do que parece.
  - Ideia central: ordenando os genes mais ativos de uma célula, ela vira uma sequência de tokens, e a mesma máquina que prevê a próxima palavra aprende a prever como a célula muda depois de um tratamento; o teste em laboratório ainda é preliminar (preprint, linhagens celulares).
  - Formato: animação de uma célula virando "frase" de genes (tokens), passando pelo modelo e saindo como lista de genes que sobem e descem
  - Fontes: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/ ; https://deepmind.google/models/gemma/cellgemma/
