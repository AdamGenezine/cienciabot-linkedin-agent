---
name: design-cienciabot
description: Identidade visual e passo a passo para criar infográficos, carrosséis e animações dos posts do CienciaBot (estilo editorial, fundo de papel, título serifado, uma cor de destaque por pilar). Use sempre que for criar, ajustar ou revisar qualquer visual de post — "faz o infográfico", "gera o visual", "cria a animação", "monta o carrossel", "ajusta o template", "muda a cor/fonte" — mesmo que o pedido não fale em identidade visual.
---

# Design CienciaBot

Os visuais precisam parecer da mesma pessoa em todo post: claros, editoriais, com um conceito por card e a animação mostrando o mecanismo acontecendo. Esta skill diz **como** o visual é. O conteúdo (o que vai em cada bloco) vem do roteiro do post.

Arquivos da identidade:
- `templates/tema.css` — **única** fonte de cores, fontes e medidas. Nunca escreva cor ou fonte fixa em outro lugar; se faltar algo, acrescente uma variável no tema.
- `templates/exemplo-grid.html` — exemplo de referência do layout grid de cards, com animações. Leia antes do primeiro visual da sessão.
- Imagens de referência de estilo: ver o CLAUDE.md. Elas mostram **estrutura e animação**, não paleta.

## A identidade em uma tela

| Item | Regra |
|------|-------|
| Fundo | Papel `--papel` (#F5F4EE). Nunca branco puro, nunca escuro. |
| Texto | Tinta `--tinta` (#172420); secundário `--tinta-suave`. |
| Cor de destaque | **Uma só por post**, definida pelo pilar (abaixo). |
| Título | Fraunces 700, uma palavra-chave na cor de destaque (`<em>`). |
| Texto corrido | Inter 400/600. |
| Rótulos, tag, código, rodapé | IBM Plex Mono 500. |
| Cards | `--card` com borda fina `--linha`, raio 12px, numerados 01, 02… em Fraunces na cor de destaque. |
| Rodapé | Linha fina de tinta, nome à esquerda e handle à direita (valores no CLAUDE.md). |

### Cor por pilar

Defina com `<body data-pilar="...">`; o tema troca a cor sozinho.

| Pilar | `data-pilar` | Destaque |
|-------|-------------|----------|
| Estatística | `estatistica` | Verde-esmeralda #0E7A55 |
| Machine Learning | `ml` | Verde-esmeralda #0E7A55 |
| IA / LLMs / Agentes | `ia` | Azul-petróleo #1F5F74 |
| Ferramentas & carreira | `ferramentas` | Azul-petróleo #1F5F74 |

Por que uma cor só: o usuário testou combinações de duas cores e rejeitou. Para diferenciar coisas dentro de um visual (treino x teste, H0 x H1, grupo A x B), use **destaque vs. tinta-suave**, linha cheia vs. tracejada, preenchido vs. contorno, ou rótulo escrito. Nunca uma segunda cor.

## Passo a passo

1. **Ler.** CLAUDE.md, o roteiro do visual e as fontes do post, `tema.css` e `exemplo-grid.html`.
2. **Pilar → cor.** Pegue o pilar no metadado do post e defina `data-pilar`.
3. **Escolher o layout** pelo tipo de conteúdo:
   - **Grid de cards** (padrão): lista de conceitos, termos, técnicas. 4 a 8 cards, 2 colunas.
   - **Cheat sheet**: conceitos com fórmula + mini-gráfico + resumo. 6 a 9 blocos numerados, cada um com caixa `.insight` curta.
   - **Fluxo**: processo, arquitetura, comparação de etapas. Caixas ligadas por setas, leitura de cima para baixo ou esquerda para direita.
   - **Carrossel**: quando o roteiro pede sequência. Capa (título grande + subtítulo), 1 ideia por slide, slide final com resumo e assinatura. Numeração `02/07` em mono no topo.
4. **Montar o HTML** usando as classes do tema (`.canvas`, `.tag`, `.titulo`, `.grid`, `.card`, `.insight`, `.rodape`, classes `s-*` no SVG). Canvas 1080×1350.
5. **Ilustrar cada bloco** com um mini-desenho em SVG que mostre a ideia (curva, pontos, caixas, setas). Traço simples, tinta + destaque, nada de clip-art ou ícone colorido de marca.
6. **Animar** (ver regras abaixo) quando o roteiro disser que ajuda.
7. **Renderizar** com Playwright: PNG 1080×1350 para infográfico, PDF com uma página 1080×1350 por slide para carrossel, vídeo da página para animação → MP4 (ffmpeg). Se faltar alguma ferramenta, pare e avise o usuário em vez de trocar de stack.
8. **Checar** (lista abaixo), abrindo a imagem gerada. Corrigir e checar de novo, no máximo 2 rodadas.

## Densidade

Média: cabe em 10–20 segundos de leitura.
- Título até ~8 palavras; subtítulo 1 linha.
- Cada card: título curto + no máximo 2 linhas de texto (~20 palavras).
- Se o conteúdo não cabe, corte ou passe para carrossel. Nunca diminua a fonte abaixo das variáveis do tema: `--t-rotulo` (20px) é o mínimo absoluto, porque o post é lido no celular.

## Animação

O usuário quer animação **sempre que ela ajudar a entender**, em dois estilos:
- **Mecanismo em ação:** o conceito acontece. Bolinha descendo a curva do gradiente, centros do K-Means indo até os grupos, curva de overfitting sendo desenhada, sinal atravessando a rede, distribuição de médias virando normal.
- **Fluxo nas setas:** pontos ou pulsos percorrendo as conexões de um diagrama, mostrando a direção do dado.

Regras:
- Só o que está na cor de destaque se move; o resto fica parado, servindo de cenário. Isso guia o olho.
- Loop de 4–8 s, com **pausa no estado final** (~25% do tempo) para a pessoa ver o resultado antes de recomeçar.
- Movimento suave (easing), nada piscando nem girando à toa.
- Tudo precisa fazer sentido no **quadro parado** também: o PNG estático é o mesmo layout, congelado no estado final.
- Saída: MP4 H.264 1080×1350, 30 fps. GIF só se ficar abaixo de ~8 MB.
- Use SVG com `<animateMotion>` / `<animate>` / `<animateTransform>` (ver `exemplo-grid.html`) ou CSS keyframes. matplotlib.animation só para gráficos de dados reais.

## Gráficos e fórmulas

- Gráficos com dados: matplotlib exportando SVG, fundo transparente, sem bordas superior/direita, eixos em `--tinta-suave`, dado principal em `--destaque`, resto em cinza. Fonte Inter.
- Fórmulas: KaTeX, cor `--tinta`; destaque só no termo que o texto está explicando.
- Números e fórmulas devem ser **idênticos** ao roteiro/fontes do post. Não arredonde nem reescreva por conta própria.

## Não fazer

- Fundo branco puro ou escuro; gradientes; sombras pesadas; brilho/neon.
- Segunda cor de destaque, arco-íris por card, cores fixas fora do `tema.css`.
- Emojis nos visuais; ícones coloridos; fotos de banco de imagem.
- Texto em inglês no visual (exceto termos técnicos consagrados, como no CLAUDE.md).
- Inventar dado, número ou fórmula que não esteja no roteiro ou nas fontes.

## Checklist do visual

- [ ] `data-pilar` certo e uma única cor de destaque na peça inteira.
- [ ] Nenhuma cor ou fonte fora do `tema.css` (procure `#` e `font-family` no HTML).
- [ ] Tamanho do arquivo final 1080×1350 (conferido com script).
- [ ] Todos os blocos do roteiro presentes, na ordem, com o texto certo.
- [ ] Nada menor que `--t-rotulo`; nada cortado ou sobreposto.
- [ ] Título com uma palavra em destaque; cards numerados.
- [ ] Rodapé com nome e handle do CLAUDE.md.
- [ ] Animação (se houver): só o destaque se move, loop com pausa no final, quadro final legível sozinho.
- [ ] Todo número e fórmula confere com o roteiro e as fontes.
