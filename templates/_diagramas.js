// Diagramas causais (X, Y, Z em círculos) desenhados a partir de uma especificação JSON.
// Convenção do projeto: seta contínua = efeito causal; ligação que é só correlação =
// linha tracejada SEM ponta, com rótulo. Diferença por traço e rótulo, nunca por cor.
// Cores e fontes: só classes s-* de templates/tema.css.
//
// spec = {
//   r: 30,                                   raio dos círculos
//   nos: { X: {x, y, rotulo, lado: "baixo"|"cima"|"esq"|"dir", destaque: bool} },
//   lig: [ {de, para, tipo: "causal"|"destaque"|"apagada"|"correlacao",
//           corte: "risco"|"corte", rotulo, lado_rotulo: "cima"|"baixo", curva: px} ],
//   textos: [ {x, y, t, classe, ancora} ],
//   quadrados: {x, y, n, cols, tam, gap, aceso: [índices]},
//   dado: {x, y, tam, rotulo}
// }
const SVGNS = "http://www.w3.org/2000/svg";
function svgEl(tag, attrs, pai) {
  const e = document.createElementNS(SVGNS, tag);
  for (const k in attrs) e.setAttribute(k, attrs[k]);
  if (pai) pai.appendChild(e);
  return e;
}

function desenharDiagrama(svg, spec) {
  const g = svgEl("g", {}, svg);
  const R = spec.r || 30;
  const nos = spec.nos || {};
  const ret = { ligs: [], nos: {} };
  const pos = k => (nos[k] ? nos[k] : spec.dado && k === "dado" ? { x: spec.dado.x, y: spec.dado.y, raio: spec.dado.tam * 0.72 } : null);

  (spec.lig || []).forEach(l => {
    const a = pos(l.de), b = pos(l.para);
    const ra = a.raio || R, rb = b.raio || R;
    const un = (x, y) => { const d = Math.hypot(x, y); return [x / d, y / d]; };
    const [ux, uy] = un(b.x - a.x, b.y - a.y);
    const curva = l.curva || 0;
    // Ponto de controle (curva > 0 = à esquerda de quem vai de "de" para "para")
    const cx = (a.x + b.x) / 2 - uy * curva, cy = (a.y + b.y) / 2 + ux * curva;
    const [sx, sy] = curva ? un(cx - a.x, cy - a.y) : [ux, uy];   // direção de saída
    const [ex, ey] = curva ? un(b.x - cx, b.y - cy) : [ux, uy];   // direção de chegada
    const folga = 8, ponta = l.tipo === "correlacao" ? 0 : 18;
    const x1 = a.x + sx * (ra + folga), y1 = a.y + sy * (ra + folga);
    const x2 = b.x - ex * (rb + folga), y2 = b.y - ey * (rb + folga);
    const xe = x2 - ex * ponta * 0.7, ye = y2 - ey * ponta * 0.7;   // fim da haste (sob a ponta)
    const classe = { causal: "s-seta", destaque: "s-seta-destaque", apagada: "s-seta-apagada", correlacao: "s-correlacao" }[l.tipo];
    const grupo = svgEl("g", {}, g);
    const d = curva ? `M${x1},${y1} Q${cx},${cy} ${xe},${ye}` : `M${x1},${y1} L${xe},${ye}`;
    const caminho = svgEl("path", { class: classe, d }, grupo);
    let cabeca = null;
    if (ponta) {
      const px = -ey, py = ex, w = 9;
      const bx = x2 - ex * ponta, by = y2 - ey * ponta;
      const cl = { causal: "s-ponta", destaque: "s-ponta-destaque", apagada: "s-ponta-apagada" }[l.tipo];
      cabeca = svgEl("path", { class: cl, d: `M${x2},${y2} L${bx + px * w},${by + py * w} L${bx - px * w},${by - py * w} Z` }, grupo);
    }
    // Ponto do meio da ligação (ápice, se for curva) e direção ali
    const mx = curva ? 0.25 * x1 + 0.5 * cx + 0.25 * xe : (x1 + x2) / 2;
    const my = curva ? 0.25 * y1 + 0.5 * cy + 0.25 * ye : (y1 + y2) / 2;
    const [tx, ty] = un(xe - x1, ye - y1), nx = -ty, ny = tx;
    if (l.corte === "risco") {          // seta "esperada" riscada: um traço inclinado
      const s = 20;
      svgEl("path", { class: "s-corte", d: `M${mx - nx * s - tx * 10},${my - ny * s - ty * 10} L${mx + nx * s + tx * 10},${my + ny * s + ty * 10}` }, grupo);
    } else if (l.corte === "corte") {   // ligação cortada: duas barras
      const s = 16;
      [-6, 6].forEach(o => svgEl("path", { class: "s-corte",
        d: `M${mx + tx * o - nx * s + tx * 6},${my + ty * o - ny * s + ty * 6} L${mx + tx * o + nx * s - tx * 6},${my + ty * o + ny * s - ty * 6}` }, grupo));
    }
    if (l.rotulo) {
      const acima = (l.lado_rotulo || "cima") === "cima";
      svgEl("text", { class: (l.tipo === "destaque" ? "s-texto-destaque" : "s-texto-suave") + " s-texto-centro",
        x: mx + (l.dx_rotulo || 0), y: my + (acima ? -16 : 30) + (l.dy_rotulo || 0) }, grupo).textContent = l.rotulo;
    }
    ret.ligs.push({ spec: l, grupo, caminho, cabeca, x1, y1, x2: xe, y2: ye, mx, my });
  });

  Object.entries(nos).forEach(([k, n]) => {
    const gn = svgEl("g", {}, g);
    svgEl("circle", { class: n.destaque ? "s-no-destaque" : "s-no", cx: n.x, cy: n.y, r: R }, gn);
    svgEl("text", { class: "s-letra", x: n.x, y: n.y + 1 }, gn).textContent = n.letra || k;
    if (n.rotulo) {
      const lado = n.lado || "baixo";
      const p = { baixo: [n.x, n.y + R + 28, "middle"], cima: [n.x, n.y - R - 14, "middle"],
                  esq: [n.x - R - 12, n.y + 7, "end"], dir: [n.x + R + 12, n.y + 7, "start"] }[lado];
      svgEl("text", { class: n.destaque ? "s-texto-destaque" : "s-texto", x: p[0], y: p[1], "text-anchor": p[2] }, gn).textContent = n.rotulo;
    }
    ret.nos[k] = gn;
  });

  if (spec.dado) {               // dado de sorteio: quadrado com 5 pintas
    const { x, y, tam } = spec.dado, h = tam / 2;
    svgEl("rect", { class: "s-no", x: x - h, y: y - h, width: tam, height: tam, rx: tam * 0.18 }, g);
    const o = tam * 0.27;
    [[-o, -o], [o, -o], [0, 0], [-o, o], [o, o]].forEach(([a, b]) => svgEl("circle", { class: "s-ponta", cx: x + a, cy: y + b, r: tam * 0.08 }, g));
    if (spec.dado.rotulo) svgEl("text", { class: "s-texto s-texto-centro", x, y: y + h + 28 }, g).textContent = spec.dado.rotulo;
  }

  if (spec.quadrados) {
    const q = spec.quadrados;
    for (let i = 0; i < q.n; i++) {
      const c = i % q.cols, l = Math.floor(i / q.cols);
      svgEl("rect", { class: (q.aceso || []).includes(i) ? "s-destaque" : "s-quadrado",
        x: q.x + c * (q.tam + q.gap), y: q.y + l * (q.tam + q.gap), width: q.tam, height: q.tam, rx: 3 }, g);
    }
  }

  (spec.textos || []).forEach(t => {
    const e = svgEl("text", { class: t.classe || "s-texto", x: t.x, y: t.y, "text-anchor": t.ancora || "middle" }, g);
    if (t.tamanho) e.style.fontSize = `var(${t.tamanho})`;
    e.textContent = t.t;
  });
  return ret;
}

function desenharTodos() {
  document.querySelectorAll("svg[data-diag]").forEach(s => desenharDiagrama(s, JSON.parse(s.dataset.diag)));
}
