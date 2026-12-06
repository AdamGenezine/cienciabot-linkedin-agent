# Roteiro do visual: Ridge, Lasso e Elastic Net

Pilar: Machine Learning, então a cor de destaque é **verde-esmeralda #0E7A55** (cor única). Cores, fontes e medidas vêm de `templates/tema.css` e da skill `design-cienciabot`. Rodapé: `{{NOME}} · {{HANDLE}}`.

Notação didática nos cards: λ (lambda). Uma nota pequena em mono diz "no scikit-learn: alpha". As fórmulas omitem constantes de escala (o sklearn usa 1/(2n) no Lasso e no Elastic Net). Isso não muda a ideia, porque só reescala o λ, mas **não use estas fórmulas como cópia literal do sklearn**.

## 1. Infográfico (infografico.png, 1080×1350)

**Título (Fraunces):** Quando a reta exagera
**Subtítulo (Inter):** Ridge, Lasso e Elastic Net: a mesma regressão linear com um "imposto" sobre os pesos

Grid de 6 cards numerados (2 colunas × 3 linhas):

| # | Rótulo (Plex Mono) | Conteúdo | Fórmula (KaTeX) | Fonte |
|---|---|---|---|---|
| 01 | LINEAR NOS PESOS | "Linear" fala dos pesos w, não do formato da curva. | `\hat y = w_1x_1 + w_2x_2 + \dots + w_px_p` | sklearn 1.1.16 |
| 02 | MÍNIMOS QUADRADOS | Escolhe os pesos com o menor erro ao quadrado. Com muitas variáveis para poucos dados, decora o acaso do treino (overfitting). | `\min_w \lVert y - Xw \rVert^2` | sklearn 1.1.1; ISLR cap. 6 |
| 03 | RIDGE · L2 | Penaliza o quadrado dos pesos. Puxa o conjunto para perto de zero, sem zerar nenhum. Bom com variáveis correlacionadas. | `\min_w \lVert y - Xw \rVert^2 + \lambda \sum_j w_j^2` | sklearn 1.1.2; Hoerl & Kennard 1970; ISLR 6.2.1 |
| 04 | LASSO · L1 | Penaliza o valor absoluto. Com λ grande o bastante, zera pesos e escolhe variáveis. | `\min_w \lVert y - Xw \rVert^2 + \lambda \sum_j \lvert w_j \rvert` | sklearn 1.1.3; Tibshirani 1996 |
| 05 | ELASTIC NET | Mistura L1 e L2. Com variáveis parecidas, tende a manter o grupo junto em vez de escolher uma ao acaso. | `\lambda\,[\,\rho \sum \lvert w_j\rvert + \tfrac{1-\rho}{2} \sum w_j^2\,]` com a nota "ρ = l1_ratio" | sklearn 1.1.5; Zou & Hastie 2005 |
| 06 | DOIS CUIDADOS | (a) Padronize as variáveis: a penalidade depende da escala. (b) Escolha λ por validação cruzada. No sklearn, λ = `alpha`. | — | ISLR 6.2.1 e 6.2.3; sklearn |

Mini-ilustração por card (estático ou mini-animação, no estilo do grid "12 termos"):
- 01: três curvas (reta, plano em perspectiva, parábola) com o rótulo "todas lineares nos pesos".
- 02: pontos com uma curva que passa por todos (sobreajuste), em traço fino.
- 03: barras de 6 coeficientes encolhendo juntas, nenhuma chega a zero.
- 04: barras encolhendo, e 3 delas viram um traço em zero.
- 05: duas barras "gêmeas" (variáveis correlacionadas) que entram e saem juntas.
- 06: régua "R$ ↔ mil R$" mais um ícone de folds da validação cruzada.

Diferenciação sem segunda cor: Ridge e Lasso pelo rótulo e pelo traço (contínuo vs. tracejado), nunca por outra cor.

## 2. Animação (animacao.mp4; gif se < ~8 MB). Mecanismo: caminho dos coeficientes

**Vale animar?** Sim. O movimento mostra o mecanismo: conforme λ cresce, os pesos do Ridge encolhem juntos e nunca tocam o zero, enquanto os do Lasso batem no zero um a um. Isso é difícil de ver numa imagem parada.

**Dados:** `coef_paths.csv`, gerado por `dados_animacao.py` (seed 42, numpy, variáveis padronizadas). 6 variáveis: x1, x2, x3 com efeito real (3, −2, 1,5) e x4, x5, x6 só ruído (efeito real 0). 60 passos por modelo, λ em escala log. Para reproduzir: `python dados_animacao.py`.

**Layout (1080×1350):** dois painéis empilhados, "RIDGE" em cima e "LASSO" embaixo.
- Eixo x: λ (escala log, crescendo para a direita). Cada painel usa o próprio eixo, porque as escalas de alpha do Ridge e do Lasso não são comparáveis.
- Eixo y: valor do coeficiente, com linha horizontal em 0 destacada.
- Linhas: x1–x3 em traço contínuo verde, x4–x6 em traço tracejado num tom mais claro do mesmo verde. Rótulo na ponta de cada linha.

**Quadros:**
1. (0–1 s) Título "O que acontece com os pesos quando o imposto sobe?" e os eixos aparecem.
2. (1–7 s) Um cursor vertical varre λ da esquerda para a direita nos dois painéis ao mesmo tempo, e as linhas vão sendo desenhadas até o cursor.
   - Lasso: quando uma linha chega a zero, aparece um pequeno "0" no ponto. A ordem nos dados é x4, x5, x6 (ruído) e depois x3, x2, x1.
   - Ridge: as linhas se aproximam de zero sem encostar.
3. (7–9 s) Legendas finais:
   - Ridge: "O conjunto encolhe. Nenhum peso chega a zero."
   - Lasso: "Um a um, os pesos chegam a zero. O ruído sai primeiro."
4. (9–10 s) Segura o quadro final com o rodapé.

**Cuidados de texto na animação (não simplificar até ficar errado):**
- Não escrever "cada peso do Ridge diminui". Nos dados, x4 e x6 crescem em valor absoluto em algum trecho. O que sempre cai é o tamanho total (a norma).
- "O ruído sai primeiro" vale **para estes dados simulados**. Não é garantia geral do Lasso. Se quiser uma frase geral, use "os pesos menos úteis tendem a sair primeiro", ou só "um a um, os pesos chegam a zero".
- Fluxo nas setas (preferência do usuário): uma seta "λ ↑" no eixo x com fluxo animado.

## 3. Carrossel

**Não recomendado** para este post. O infográfico de 6 cards e a animação já cobrem a sequência. Se o usuário quiser mesmo assim, use 7 slides: capa, um slide por card (01–06) e um slide com a animação estática (quadro final).
