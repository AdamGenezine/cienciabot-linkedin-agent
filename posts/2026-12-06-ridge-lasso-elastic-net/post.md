Com variáveis demais, a regressão linear começa a decorar ruído.
A saída é cobrar um "imposto" de cada peso do modelo.

Antes, um lembrete: o "linear" da regressão linear fala dos pesos (os números que multiplicam cada variável), não do formato da curva.

O ajuste clássico, por mínimos quadrados, escolhe os pesos que deixam o erro ao quadrado o menor possível. Com muitas variáveis para poucos dados, ele se ajusta até ao acaso do treino e erra em dados novos. Isso é overfitting.

A regularização muda a conta: erro + uma penalidade pelo tamanho dos pesos. Um número, o lambda, define quanto custa esse imposto.

👉 Ridge: penaliza os pesos ao quadrado. Puxa o conjunto para perto de zero, mas não zera nenhum. Ajuda quando as variáveis andam juntas.
👉 Lasso: penaliza o valor absoluto. Com lambda grande o bastante, zera alguns pesos, e o modelo fica com menos variáveis.
👉 Elastic Net: mistura as duas penalidades. Se duas variáveis são muito parecidas, o Lasso tende a ficar com uma quase ao acaso; o Elastic Net tende a manter as duas.

Dois cuidados práticos:
1. Padronize as variáveis antes. A penalidade depende da escala: medir renda em reais ou em milhares de reais muda o resultado.
2. Escolha o lambda por validação cruzada (testando em partes dos dados que o modelo não viu), não no olho. No scikit-learn ele se chama alpha.

Você costuma usar o Lasso para escolher variáveis ou prefere o Ridge?

#MachineLearning #DataScience #RegressaoLinear #Regularizacao
