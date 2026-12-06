"""Dados SINTÉTICOS para a animação do confundidor: temperatura, sorvete e afogamentos.

Nada aqui é dado real. É uma ilustração construída para mostrar o mecanismo:
a temperatura (Z) empurra as vendas de sorvete (X) e os afogamentos (Y).
Por construção, X NÃO tem efeito nenhum sobre Y. Mesmo assim, X e Y aparecem
bem correlacionados quando olhamos todos os dias juntos. Quando separamos os
dias em faixas estreitas de temperatura (fixamos Z), a correlação dentro de
cada faixa fica perto de zero.

Modelo (seed fixa, só numpy):
  Z  = temperatura do dia, uniforme entre 14 e 35 °C
  X  = 20 + 6 * Z + ruído normal (desvio 21)       -> sorvetes vendidos no dia
  Y  = 0,25 * Z + ruído normal (desvio 0,875)      -> índice de afogamentos (unidade arbitrária)
Os desvios foram escolhidos para que a temperatura explique cerca de 75% da
variação de X e de Y (correlação total esperada perto de 0,75).
Os ruídos de X e Y são independentes entre si. A única ligação entre X e Y é Z.

Saída: confundidor.csv na mesma pasta, com colunas
  dia, temperatura, faixa, sorvete, afogamentos
e um resumo no terminal com as correlações.

Uso: python dados_animacao.py
"""

from pathlib import Path

import numpy as np

SEED = 42
N = 1400                      # dias simulados (200 por faixa, em média)
T_MIN, T_MAX = 14.0, 35.0
FAIXAS = [(a, a + 3) for a in range(14, 35, 3)]
# 7 faixas de 3 °C (14-17, ..., 32-35). Usadas para "fixar" Z na animação.
# Dentro de uma faixa a temperatura ainda varia um pouco, então sobra uma
# correlação pequena esperada (cerca de 0,05), além do sorteio da amostra.


def gerar(rng):
    z = rng.uniform(T_MIN, T_MAX, size=N)
    x = 20 + 6 * z + rng.normal(0, 21, size=N)
    y = 0.25 * z + rng.normal(0, 0.875, size=N)
    return z, x, y


def faixa_de(t):
    for a, b in FAIXAS:
        if a <= t < b or (b == T_MAX and t == b):
            return f"{a}-{b}"
    raise ValueError(t)


def corr(a, b):
    return float(np.corrcoef(a, b)[0, 1])


def main():
    rng = np.random.default_rng(SEED)
    z, x, y = gerar(rng)
    faixas = np.array([faixa_de(t) for t in z])

    saida = Path(__file__).with_name("confundidor.csv")
    with saida.open("w", encoding="utf-8") as f:
        f.write("dia,temperatura,faixa,sorvete,afogamentos\n")
        for i in range(N):
            f.write(f"{i + 1},{z[i]:.2f},{faixas[i]},{x[i]:.1f},{y[i]:.3f}\n")

    print(f"Correlação total sorvete x afogamentos (n={N}): {corr(x, y):.3f}")
    print(f"Correlação temperatura x sorvete: {corr(z, x):.3f}")
    print(f"Correlação temperatura x afogamentos: {corr(z, y):.3f}")

    # Correlação parcial: tira o efeito linear de Z de X e de Y e correlaciona os resíduos.
    A = np.column_stack([np.ones(N), z])
    rx = x - A @ np.linalg.lstsq(A, x, rcond=None)[0]
    ry = y - A @ np.linalg.lstsq(A, y, rcond=None)[0]
    print(f"Correlação parcial (fixando temperatura): {corr(rx, ry):.3f}")

    print("Dentro de cada faixa de temperatura:")
    for a, b in FAIXAS:
        m = faixas == f"{a}-{b}"
        print(f"  {a}-{b} °C: n={m.sum():3d}  r = {corr(x[m], y[m]):+.3f}")
    # Correlação "dentro das faixas" juntando todas: tira a média de cada faixa.
    xd, yd = x.copy(), y.copy()
    for a, b in FAIXAS:
        m = faixas == f"{a}-{b}"
        xd[m] -= x[m].mean()
        yd[m] -= y[m].mean()
    print(f"Correlação dentro das faixas (todas juntas): {corr(xd, yd):.3f}")
    print("Arquivo salvo:", saida.name)


if __name__ == "__main__":
    main()
