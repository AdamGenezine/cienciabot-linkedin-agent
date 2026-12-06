# Roteiro do visual: Correlação não é causalidade, mas então o que é?

Pilar: Estatística, então a cor de destaque é **verde-esmeralda #0E7A55** (cor única). Cores, fontes e medidas vêm de `templates/tema.css` e da skill `design-cienciabot`. Rodapé: `{{NOME}} · {{HANDLE}}`.

Convenção dos diagramas de setas (mesma em todos os visuais): letras em círculos, **X** = o que parece ser a causa, **Y** = o efeito, **Z** = terceira variável. Seta contínua = efeito causal. Ligação que é só correlação: linha tracejada **sem ponta de seta**, com o rótulo "correlação". Diferenciar por traço e rótulo, nunca por uma segunda cor.

## 1. Infográfico (infografico.png, 1080×1350)

**Título (Fraunces):** Correlação não é causalidade
**Subtítulo (Inter):** 3 perguntas antes de concluir "X causa Y"

Grid de 4 cards numerados (2 × 2). Os cards 01 a 03 são as perguntas; o 04 é a resposta, com um destaque discreto (borda ou fundo levemente mais forte no mesmo verde).

| # | Rótulo (Plex Mono) | Pergunta (título do card) | Conteúdo | Mini-diagrama | Fonte |
|---|---|---|---|---|---|
| 01 | CONFUNDIDOR | Tem uma terceira variável puxando as duas? | Dia quente → mais sorvete e mais afogamentos. Compare só dias de temperatura parecida e a ligação quase some. *(exemplo ilustrativo)* | Z (calor) com duas setas: Z → X (sorvete), Z → Y (afogamentos); X ‒ ‒ Y tracejado | Hernán & Robins, cap. 6–7 |
| 02 | CAUSALIDADE REVERSA | A seta pode estar ao contrário? | Pouco exercício e morte precoce andam juntos? Uma doença ainda sem diagnóstico pode fazer a pessoa se mexer menos. | X (exercício) ← Y (saúde), com a seta "esperada" X → Y riscada em traço fino | Hernán & Robins, cap. 7 |
| 03 | COINCIDÊNCIA | Pode ser só acaso? | Margarina (EUA) × divórcio no Maine, 2000–2009: r = 0,99. Achado depois de cruzar 25.237 séries. 20 testes com 5% de alarme falso → 64% de chance de ao menos um. | X ‒ ‒ Y tracejado, sem Z e sem seta; ao lado, 20 quadradinhos com 1 aceso | tylervigen.com (par 5920); cálculo 1 − 0,95²⁰ |
| 04 | O QUE SUSTENTA | Sorteie | Experimento randomizado (A/B test): o sorteio espalha os confundidores por igual entre os grupos. Sem sorteio possível: experimentos naturais (Nobel de Economia 2021). | Moeda/dado → X → Y; o Z aparece "desligado" (seta Z → X cortada) | Kohavi et al. 2009; nobelprize.org 2021 |

Cuidados de texto:
- Card 01: manter "(exemplo ilustrativo)" em Plex Mono pequeno. Não há dado real de sorvete × afogamentos no post.
- Card 03: se mostrar mini-gráfico da margarina, usar os 10 pontos de `fontes.md` e **não** truncar o eixo Y sem avisar (o próprio Vigen avisa que os gráficos dele truncam o eixo). Mais simples: só o número r = 0,99.
- Card 03: "64%" vale para testes independentes e sem nenhum efeito real. Se faltar espaço, escreva "20 testes independentes".
- Card 04: não escrever "prova causalidade". Usar "o padrão para testar causa" ou "sustenta".

## 2. Carrossel (carrossel.pdf, 1080×1350 por página): recomendado

**Vale?** Sim. O post é uma sequência de perguntas, e cada uma pede um diagrama de setas próprio. Uma página por pergunta deixa o diagrama grande e legível no celular.

| Página | Título | Conteúdo | Diagrama | Fonte |
|---|---|---|---|---|
| 1 · Capa | Correlação não é causalidade | Subtítulo: "Então o que é? 3 perguntas antes de dizer que X causa Y". | X ‒ ‒ Y tracejado com um "?" sobre a linha | — |
| 2 · Antes | Correlação é andar junto | "Duas coisas que sobem e descem juntas. Pode ser real e não dizer nada sobre o porquê." Três caminhos possíveis: X → Y, Y → X, Z → ambos, mais o acaso. | Quatro mini-diagramas lado a lado | Hernán & Robins, cap. 6 |
| 3 · Pergunta 1 | Tem uma terceira variável puxando as duas? | Calor → sorvete; calor → afogamentos. "Compare só dias de temperatura parecida e a ligação quase some." Nome: confundidor. Rodapé: "exemplo ilustrativo". | Z no topo, setas contínuas para X e Y; X ‒ ‒ Y tracejado embaixo | Hernán & Robins, cap. 6–7 |
| 4 · Pergunta 2 | A seta pode estar ao contrário? | "Quem se exercita pouco morre mais cedo? Uma doença ainda sem diagnóstico pode fazer a pessoa se mexer menos." | Em cima: X → Y riscado ("o que parece"). Embaixo: Y → X ("o que pode ser") | Hernán & Robins, cap. 7 |
| 5 · Pergunta 3 | Pode ser só coincidência? | "Margarina por pessoa nos EUA × divórcio no Maine, 2000–2009: r = 0,99." "Achado depois de cruzar 25.237 séries de dados." | X ‒ ‒ Y tracejado sozinho (nenhuma seta, nenhum Z) | tylervigen.com |
| 6 · Pergunta 3 (cont.) | Quanto mais testes, mais alarmes falsos | "20 testes independentes, cada um com 5% de chance de alarme falso → 64% de chance de ao menos um." | Grade de 20 quadradinhos; 1 aceso em verde, com a conta 1 − 0,95²⁰ ≈ 0,64 em Plex Mono | cálculo (fontes.md) |
| 7 · Fechamento | O que sustenta causalidade? | "Sorteie quem recebe a mudança (A/B test): os confundidores se espalham por igual entre os grupos. Quando sortear não dá: experimentos naturais (Nobel de Economia 2021)." | Moeda → X → Y, com a seta Z → X cortada; Z continua ligado só a Y | Kohavi et al. 2009; Hernán & Robins, cap. 2; nobelprize.org |
| 8 · Pergunta final | — | "Qual correlação suspeita você já viu virar manchete?" | — | — |

Opcional na página 6: referência à tirinha xkcd 882 ("Significant", das jujubas verdes) só como texto e link, sem reproduzir a imagem.

## 3. Animação (animacao.mp4; gif se < ~8 MB). Mecanismo: o confundidor

**Vale animar?** Sim. O movimento mostra o mecanismo: a nuvem de pontos inteira parece uma ligação forte entre sorvete e afogamentos, mas, quando os dias são separados por temperatura, cada grupo fica sem inclinação. Ver a nuvem "se desmontar" em faixas é difícil de mostrar numa imagem parada.

**Dados: SINTÉTICOS.** `confundidor.csv`, gerado por `dados_animacao.py` (seed 42, só numpy). 1400 dias simulados. Por construção, a temperatura (Z) empurra o sorvete (X) e os afogamentos (Y), e **o sorvete não tem efeito nenhum sobre os afogamentos**. O índice de afogamentos é uma unidade arbitrária. Para reproduzir: `python dados_animacao.py`.

Números conferidos pelo script (usar nas legendas, arredondados):
- correlação total sorvete × afogamentos: r = 0,75;
- dentro de cada faixa de 3 °C: entre −0,03 e +0,11; todas as faixas juntas: 0,04. Escrever "r ≈ 0" ou "quase zero", nunca "r = 0".

**Selo obrigatório**, fixo no canto durante toda a animação (Plex Mono pequeno): `dados simulados · ilustração`.

**Layout (1080×1350):** diagrama de setas no terço de cima (Z → X, Z → Y), gráfico de dispersão nos dois terços de baixo. Eixo x: sorvetes vendidos no dia. Eixo y: índice de afogamentos. Ponto pequeno (1400 pontos), cor da temperatura em **tons do mesmo verde** (claro = frio, escuro = quente); nunca uma segunda cor.

**Quadros:**
1. (0–2 s) Título: "Sorvete causa afogamento?" Os pontos aparecem todos em cinza-verde neutro. Uma reta de tendência sobe. Legenda: "r = 0,75".
2. (2–4 s) Entra o diagrama: o Z (temperatura) aparece em cima e as setas Z → X e Z → Y são desenhadas com fluxo animado. Ao mesmo tempo, os pontos ganham o tom da temperatura (claro → escuro), e fica visível que o canto de cima à direita é todo de dias quentes.
3. (4–8 s) "Fixando Z": os pontos se separam em 7 faixas de temperatura (14–17 °C, ..., 32–35 °C). Opção A: cada faixa desliza para um pequeno painel próprio, lado a lado. Opção B: uma faixa por vez fica acesa e as outras esmaecem. Em cada faixa aparece uma reta quase horizontal e o rótulo "r ≈ 0".
4. (8–10 s) No diagrama, a linha tracejada X ‒ ‒ Y some. Legenda final: "Dentro de cada faixa de temperatura, a ligação quase some. Quem puxava as duas era o calor."
5. (10–11 s) Segura o quadro final com o rodapé.

**Cuidados de texto na animação (não simplificar até ficar errado):**
- Não escrever "a correlação vira zero". Nos dados ela fica perto de zero, e os números estão acima.
- Não sugerir que o exemplo é dado real. O selo "dados simulados · ilustração" fica visível o tempo todo.
- Não dizer que "controlar por Z sempre resolve". Só resolve quando Z é a única ligação, como neste exemplo construído. Se couber, uma nota final em Plex Mono: "na vida real, pode haver confundidores que você não mediu → por isso o sorteio".
