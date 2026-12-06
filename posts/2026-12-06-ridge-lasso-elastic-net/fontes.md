# Fontes: Ridge, Lasso e Elastic Net

Todas acessadas em **2026-12-06**. Metadados dos papers conferidos na API do Crossref (as páginas das editoras bloquearam acesso automático).

## Fontes primárias

1. **scikit-learn 1.9.1, "1.1. Linear Models"** (documentação oficial)
   https://scikit-learn.org/stable/modules/linear_model.html
   - 1.1.2 Ridge: objetivo `min_w ||Xw − y||²₂ + α||w||²₂`; "the larger the value of α, the greater the amount of shrinkage and thus the coefficients become more robust to collinearity".
   - 1.1.3 Lasso: objetivo `min_w (1/(2n))||Xw − y||²₂ + α||w||₁`; "it is able to set coefficients exactly to zero".
   - 1.1.5 Elastic-Net: objetivo com `αρ||w||₁ + α(1−ρ)/2 ||w||²₂`; mistura controlada por `l1_ratio`; "Lasso is likely to pick one of these at random, while elastic-net is likely to pick both" (variáveis correlacionadas).
   - 1.1.16 Polynomial regression: "this is still a linear model" / "the model is linear in w" (base para "linear é nos pesos").
   - O parâmetro de penalidade se chama `alpha` nas classes `Ridge`, `Lasso` e `ElasticNet`.

2. **Hoerl, A. E. & Kennard, R. W. (1970).** Ridge Regression: Biased Estimation for Nonorthogonal Problems. *Technometrics*, 12(1), 55–67.
   https://doi.org/10.1080/00401706.1970.10488634
   - Paper original do Ridge. Não é citado no texto do post: fica como referência para o visual e para comentários.

3. **Tibshirani, R. (1996).** Regression Shrinkage and Selection Via the Lasso. *Journal of the Royal Statistical Society, Series B*, 58(1), 267–288.
   https://doi.org/10.1111/j.2517-6161.1996.tb02080.x
   - Resumo: o lasso "tends to produce some coefficients that are exactly 0 and hence gives interpretable models".

4. **Zou, H. & Hastie, T. (2005).** Regularization and Variable Selection Via the Elastic Net. *Journal of the Royal Statistical Society, Series B*, 67(2), 301–320.
   https://doi.org/10.1111/j.1467-9868.2005.00503.x
   - Resumo: o elastic net "encourages a grouping effect, where strongly correlated predictors tend to be in or out of the model together".

## Livro-texto (fonte secundária de referência, PDF gratuito dos autores)

5. **James, G., Witten, D., Hastie, T. & Tibshirani, R.** *An Introduction to Statistical Learning* (1ª ed., 7ª impressão). Springer.
   Página: https://www.statlearning.com/ · PDF: https://www.statlearning.com/s/ISLR-Seventh-Printing.pdf
   - Cap. 6, introdução (p. 203–204): se n não é muito maior que p, "there can be a lot of variability in the least squares fit, resulting in overfitting"; shrinkage "has the effect of reducing variance".
   - Seção 2.2.2: overfitting = erro pequeno no treino e grande em dados novos, porque o método pega padrões "caused by random chance".
   - Seção 6.2.1 (Ridge): o Ridge "will shrink all of the coefficients towards zero, but it will not set any of them exactly to zero (unless λ = ∞)"; a norma ℓ2 dos coeficientes "will always decrease" quando λ cresce; os coeficientes do Ridge dependem da escala (exemplo: renda em dólares vs. milhares de dólares), por isso "it is best to apply ridge regression after standardizing the predictors".
   - Seção 6.2.2 (Lasso): a penalidade ℓ1 força alguns coeficientes a exatamente zero "when the tuning parameter λ is sufficiently large".
   - Seção 6.2.3: escolha de λ por validação cruzada (grade de valores, escolhe o de menor erro de validação cruzada).

## Mapa afirmação → fonte (post.md)

| Afirmação no post | Fonte |
|---|---|
| "Linear" se refere aos pesos, não ao formato da curva | [1] seção 1.1.16 |
| Mínimos quadrados minimiza o erro ao quadrado | [1] seção 1.1.1; [5] cap. 6 |
| Muitas variáveis para poucos dados → overfitting, erra em dados novos | [5] cap. 6 intro, seção 2.2.2 |
| Regularização = erro + penalidade pelo tamanho dos pesos, controlada por λ | [1] 1.1.2, 1.1.3; [5] 6.2 |
| Ridge penaliza quadrados, encolhe e não zera | [1] 1.1.2; [5] 6.2.1 |
| Ridge ajuda com variáveis correlacionadas | [1] 1.1.2 ("robust to collinearity") |
| Lasso penaliza valor absoluto; com λ grande o bastante zera alguns | [1] 1.1.3; [3]; [5] 6.2.2 |
| Elastic Net mistura as duas penalidades | [1] 1.1.5; [4] |
| Correlacionadas: Lasso tende a pegar uma quase ao acaso, Elastic Net tende a manter as duas | [1] 1.1.5; [4] (efeito de agrupamento) |
| Padronizar: penalidade depende da escala (renda em reais vs. milhares) | [5] 6.2.1 (exemplo original em dólares) |
| λ por validação cruzada | [5] 6.2.3 |
| No scikit-learn, λ se chama alpha | [1] |

## Checagem numérica

`dados_animacao.py` (seed 42, só numpy) confirma nos dados simulados:
- a norma L2 dos coeficientes do Ridge cai sempre quando alpha cresce, e nenhum coeficiente chega a exatamente zero;
- **dois coeficientes de ruído do Ridge (x4, x6) aumentam em valor absoluto em algum trecho**, por isso o texto diz "puxa o conjunto", e não "cada peso diminui";
- o Lasso zera primeiro as 3 variáveis de ruído (passos 29, 33, 34) e só depois as com efeito real (53, 55, 58);
- as soluções do Lasso foram conferidas pelas condições de otimalidade (KKT) para alpha = 0,05; 0,3; 1,0; 2,0.
