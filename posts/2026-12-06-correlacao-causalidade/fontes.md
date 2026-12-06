# Fontes: Correlação não é causalidade, mas então o que é?

Todas acessadas em **2026-12-06**. Metadados de papers conferidos na API do Crossref.

## Fontes primárias

1. **Hernán, M. A. & Robins, J. M.** *Causal Inference: What If.* Boca Raton: Chapman & Hall/CRC (citação indicada pelos autores: 2020). Versão online gratuita de 19/08/2026.
   Página: https://miguelhernan.org/whatifbook · PDF: https://miguelhernan.org/s/hernanrobins_WhatIf_19aug26.pdf
   - Cap. 6: "two variables are (marginally) associated if one causes the other, or if they share common causes" e, além disso, "chance or random variability [...] results in chance associations that become smaller when the size of the study population increases". É a base das três perguntas (causa comum, direção, acaso).
   - Cap. 6: exemplo do isqueiro e câncer de pulmão, com o cigarro como causa comum (alternativa ao sorvete, se o visual quiser um segundo exemplo).
   - Cap. 6: "Blocking the flow of association between treatment and outcome through the common cause is the graph-based justification to use stratification" (base para "compare só dias de temperatura parecida").
   - Cap. 7: confundimento = viés por causas comuns de tratamento e desfecho; "association is not causation".
   - Cap. 7 (exemplo de estilo de vida): "subclinical disease U results both in lack of exercise A and an increased risk of clinical disease Y. This form of confounding is often referred to as reverse causation". Base da pergunta 2.
   - Cap. 2: "Randomization is so highly valued because it is expected to produce exchangeability". Cap. 7: no experimento randomizado "confounding is not expected because treatment assignment is solely determined by the flip of a coin".

2. **Kohavi, R., Longbotham, R., Sommerfield, D. & Henne, R. M. (2009).** Controlled experiments on the web: survey and practical guide. *Data Mining and Knowledge Discovery*, 18(1), 140–181.
   https://doi.org/10.1007/s10618-008-0114-1 · PDF dos autores: https://ai.stanford.edu/~ronnyk/2009controlledExperimentsOnTheWebSurvey.pdf
   - Resumo: experimentos controlados, "also called randomized experiments, A/B tests", "embody the best scientific design for establishing a causal relationship".
   - Seção final: "Controlled experiments neutralize confounding variables by distributing them equally over all values through random assignment". Base para "sortear espalha os confundidores por igual entre os grupos".

3. **Tyler Vigen, Spurious Correlations.**
   - Par margarina × divórcio: https://tylervigen.com/spurious/correlation/5920_per-capita-consumption-of-margarine_correlates-with_the-divorce-rate-in-maine
     "Per capita consumption of margarine" (EUA, libras por pessoa) × "The divorce rate in Maine", 2000–2009. Página informa r = 0.9925585, r² = 0.9851723, p = 1.3E-8.
     Fontes citadas pela página: consumo de margarina, "US Department of Agriculture" (link para tabela do Statistical Abstract 2012, Census: https://www.census.gov/compendia/statab/2012/tables/12s0217.xls); divórcio, "CDC National Vital Statistics" (https://www.cdc.gov/nchs/nvss/marriage-divorce.htm).
   - Página geral: https://tylervigen.com/spurious-correlations
     "I have 25,237 variables in my database. I compare all these variables against each other to find ones that randomly match up. That's 636,906,169 correlation calculations! This is called 'data dredging.'" e "any sufficiently large dataset will yield strong correlations completely at random". A página também avisa que os eixos Y dos gráficos são truncados (não reproduzir os gráficos dele sem esse aviso).

4. **Comitê do Prêmio de Ciências Econômicas em memória de Alfred Nobel, 2021** (comunicado de imprensa).
   https://www.nobelprize.org/prizes/economic-sciences/2021/press-release/
   - Metade para David Card "for his empirical contributions to labour economics" e metade para Joshua D. Angrist e Guido W. Imbens "for their methodological contributions to the analysis of causal relationships".
   - "shown what conclusions about cause and effect can be drawn from natural experiments"; "The key is to use situations in which chance events or policy changes result in groups of people being treated differently, in a way that resembles clinical trials in medicine." Base para "situações parecidas com um sorteio".

5. **ASA (2016).** Comunicado "American Statistical Association Releases Statement on Statistical Significance and P-Values", 7/3/2016. https://www.amstat.org/asa/files/pdfs/p-valuestatement.pdf
   Artigo: Wasserstein, R. L. & Lazar, N. A. (2016). The ASA Statement on p-Values: Context, Process, and Purpose. *The American Statistician*, 70(2), 129–133. https://doi.org/10.1080/00031305.2016.1154108
   - Princípio 4: "Proper inference requires full reporting and transparency"; cita "p-hacking" e "data dredging" como práticas problemáticas. Contexto para a pergunta 3 (não citado literalmente no post).

## Ilustrações (não são dados)

- **Sorvete × afogamentos:** exemplo didático clássico, usado **como ilustração**. O post não traz nenhum número sobre ele, e o gancho começa com "Imagine que". Não encontrei fonte primária com dados reais desse par, então ele fica só como hipótese.
- **Exercício × mortalidade:** o post usa uma condicional ("Se quem se exercita pouco morre mais cedo...") e não afirma o tamanho de nenhum efeito. O mecanismo (doença subclínica reduz o exercício) vem de [1], cap. 7. Nuance: Hernán & Robins classificam isso tecnicamente como confundimento pela doença não diagnosticada, "often referred to as reverse causation". No post, a "seta ao contrário" é saúde → exercício, o que bate com esse uso.
- **xkcd 882 "Significant"** (https://xkcd.com/882/): tirinha das jujubas, opcional no carrossel como referência. O post não depende dela.

## Mapa afirmação → fonte (post.md)

| Afirmação no post | Fonte |
|---|---|
| Correlação pode ser real e não dizer o porquê | [1] cap. 6 e 7 |
| Terceira variável puxando as duas = confundidor; comparar dentro de faixas parecidas corta essa ligação | [1] cap. 6 (estratificação) e cap. 7 |
| Doença sem diagnóstico faz a pessoa se mexer menos (seta ao contrário) | [1] cap. 7 |
| Margarina por pessoa (EUA) × divórcio no Maine, 2000–2009, correlação 0,99 | [3] (r = 0,9926, recalculado por script, abaixo) |
| Quem achou o par cruzou mais de 25 mil séries entre si | [3] (25.237 variáveis) |
| Mais comparações → mais achados ao acaso | [1] cap. 6; [3]; [5] |
| 20 testes independentes com 5% de alarme falso → 64% de chance de ao menos um | Cálculo: 1 − 0,95²⁰ (abaixo) |
| Experimento randomizado / A/B test é o padrão para causalidade | [2]; [1] cap. 2 |
| Sortear espalha os confundidores por igual entre os grupos | [2]; [1] cap. 7 |
| Experimentos naturais = situações parecidas com sorteio; tema do Nobel de Economia de 2021 | [4] |

## Checagens numéricas (rodadas em 2026-12-06)

- **r da margarina:** com os 10 pares anuais publicados na página [3] (margarina 8,2; 7; 6,5; 5,3; 5,2; 4; 4,6; 4,5; 4,2; 3,7 · divórcio 5; 4,7; 4,6; 4,4; 4,3; 4,1; 4,2; 4,2; 4,2; 4,1), `numpy.corrcoef` dá **0,99256**, igual ao da página.
- **64%:** `1 - 0.95**20` = **0,6415**. Supõe 20 testes independentes e nenhum efeito real em nenhum deles. Com testes dependentes o número muda, por isso o post diz "independentes".
- **Dados da animação (sintéticos):** `dados_animacao.py` (seed 42, só numpy) gera `confundidor.csv` com 1400 dias simulados. Por construção, o sorvete não tem efeito nenhum sobre os afogamentos; os dois dependem só da temperatura. Resultado:
  - correlação total sorvete × afogamentos: **0,749**;
  - correlação parcial, descontando a temperatura: **−0,022**;
  - dentro de cada faixa de 3 °C: entre **−0,028 e +0,112** (n ≈ 190 a 214 por faixa); todas as faixas juntas, descontando a média de cada uma: **0,042**.
  - O resto de correlação dentro das faixas é esperado: a temperatura ainda varia um pouco dentro de cada faixa de 3 °C, e há a variação do sorteio. Por isso o visual deve dizer "quase some" ou "fica perto de zero", e não "vira exatamente zero".
