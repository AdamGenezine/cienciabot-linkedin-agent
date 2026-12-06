"""Dados de referência para a animação "caminho dos coeficientes: Ridge vs Lasso".

Reproduzível (seed fixa) e só com numpy. Gera dados simulados, padroniza as
variáveis e calcula os coeficientes de Ridge e Lasso para uma grade de lambdas.

Objetivos usados (mesma convenção do scikit-learn, onde lambda se chama alpha):
  Ridge: min_w ||y - Xw||^2 + alpha * ||w||_2^2
  Lasso: min_w (1 / (2n)) * ||y - Xw||^2 + alpha * ||w||_1
As escalas de alpha são diferentes entre os dois. Por isso cada painel da
animação usa o próprio eixo (log de alpha), e não se compara alpha entre eles.

Saída: coef_paths.csv na mesma pasta, com colunas
  modelo, passo, alpha, x1..x6, norma
e um resumo no terminal.

Uso: python dados_animacao.py
"""

from pathlib import Path

import numpy as np

SEED = 42
N = 120          # observações
NOMES = ["x1", "x2", "x3", "x4", "x5", "x6"]
# Coeficientes verdadeiros: 3 variáveis com efeito, 3 só ruído.
BETA = np.array([3.0, -2.0, 1.5, 0.0, 0.0, 0.0])
N_PASSOS = 60    # quadros da animação


def gerar_dados(rng):
    X = rng.normal(size=(N, len(BETA)))
    y = X @ BETA + rng.normal(scale=1.0, size=N)
    # Padroniza X (média 0, desvio 1) e centraliza y: sem isso a penalidade
    # trataria as variáveis de forma desigual (ISLR, seção 6.2.1).
    X = (X - X.mean(axis=0)) / X.std(axis=0)
    y = y - y.mean()
    return X, y


def ridge(X, y, alpha):
    p = X.shape[1]
    return np.linalg.solve(X.T @ X + alpha * np.eye(p), X.T @ y)


def lasso(X, y, alpha, w0=None, iters=2000, tol=1e-10):
    """Descida por coordenadas com soft-thresholding."""
    n, p = X.shape
    w = np.zeros(p) if w0 is None else w0.copy()
    z = (X ** 2).sum(axis=0) / n
    for _ in range(iters):
        w_old = w.copy()
        for j in range(p):
            r = y - X @ w + X[:, j] * w[j]
            rho = X[:, j] @ r / n
            w[j] = np.sign(rho) * max(abs(rho) - alpha, 0.0) / z[j]
        if np.max(np.abs(w - w_old)) < tol:
            break
    return w


def main():
    rng = np.random.default_rng(SEED)
    X, y = gerar_dados(rng)

    alphas_ridge = np.logspace(-2, 4, N_PASSOS)
    alphas_lasso = np.logspace(-3, np.log10(3.5), N_PASSOS)

    ols = np.linalg.lstsq(X, y, rcond=None)[0]
    linhas = []

    caminho_ridge = []
    for i, a in enumerate(alphas_ridge):
        w = ridge(X, y, a)
        caminho_ridge.append(w)
        linhas.append(("ridge", i, a, w))

    caminho_lasso = []
    w = None
    for i, a in enumerate(alphas_lasso):
        w = lasso(X, y, a, w0=w)  # warm start
        caminho_lasso.append(w.copy())
        linhas.append(("lasso", i, a, w.copy()))

    saida = Path(__file__).with_name("coef_paths.csv")
    with saida.open("w", encoding="utf-8") as f:
        f.write("modelo,passo,alpha," + ",".join(NOMES) + ",norma\n")
        for modelo, i, a, w in linhas:
            norma = np.linalg.norm(w, 2) if modelo == "ridge" else np.abs(w).sum()
            f.write(f"{modelo},{i},{a:.6g}," + ",".join(f"{c:.5f}" for c in w)
                    + f",{norma:.5f}\n")

    cr = np.array(caminho_ridge)
    cl = np.array(caminho_lasso)

    print("OLS (sem penalidade):", np.round(ols, 2))
    print("Ridge, menor alpha:  ", np.round(cr[0], 2))
    print("Ridge, maior alpha:  ", np.round(cr[-1], 3))
    print("Lasso, menor alpha:  ", np.round(cl[0], 2))
    print("Lasso, maior alpha:  ", np.round(cl[-1], 3))

    # Checagens que o texto e o visual assumem:
    normas = np.linalg.norm(cr, axis=1)
    print("Norma L2 do Ridge sempre cai com alpha:", bool(np.all(np.diff(normas) <= 1e-12)))
    print("Algum coef. do Ridge exatamente zero:", bool(np.any(cr == 0.0)))
    sobe = [NOMES[j] for j in range(cr.shape[1])
            if np.any(np.diff(np.abs(cr[:, j])) > 1e-9)]
    print("Coeficientes do Ridge cujo |valor| sobe em algum trecho:", sobe or "nenhum")
    # Ordem em que o Lasso zera cada coeficiente (primeiro passo em que fica 0)
    ordem = []
    for j, nome in enumerate(NOMES):
        zeros = np.where(cl[:, j] == 0.0)[0]
        ordem.append((int(zeros[0]) if zeros.size else None, nome))
    print("Passo em que o Lasso zera cada variável:", sorted(ordem, key=lambda t: (t[0] is None, t[0])))
    print("Arquivo salvo:", saida.name)


if __name__ == "__main__":
    main()
