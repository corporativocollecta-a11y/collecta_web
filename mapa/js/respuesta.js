// ============================================================================
// Respuesta al inicio de cada pestaña (México): una oración que contesta, tres cifras y una gráfica sencilla.
// El resto del panel va en secciones cerradas (js/secciones.js), agrupadas por tema.
// ============================================================================
(function () {
  const en = () => !!window.Idioma?.activo?.();
  const tx = (es, ing) => en() ? ing : es;
  const MES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"];
  const MES_EN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  const fecha = md => { const [m, d] = md.split("-").map(Number); return en() ? `${MES_EN[m - 1]} ${d}` : `${d} ${MES[m - 1]}`; };

  // titulo y sub: textos (cada uno en su nodo, para js/idioma.js) · cifras: [[valor, etiqueta]] · notas: HTML
  function bloque({ titulo, sub, cifras = [], grafica = "", notas = [] }) {
    return `<div class="respuesta">
      <p class="resp-titulo" role="heading" aria-level="3">${titulo}</p>
      ${sub ? `<p class="resp-sub">${sub}</p>` : ""}
      ${cifras.length ? `<div class="resp-cifras">${cifras.map(([v, t]) => `<div><b>${v}</b><span>${t}</span></div>`).join("")}</div>` : ""}
      ${grafica}
      ${notas.filter(Boolean).map(n => `<p class="resp-nota">${n}</p>`).join("")}
    </div>`;
  }

  // Barras comparables entre sí: [[nombre, valor, texto, color]]
  function barras(titulo, items) {
    const max = Math.max(...items.map(x => x[1]), 0) || 1;
    return `<figure class="resp-graf"><figcaption>${titulo}</figcaption>${items.map(([n, v, t, c]) =>
      `<div class="resp-barra"><span>${n}</span><b>${t}</b><i><em style="width:${v > 0 ? Math.max(0.8, v / max * 100).toFixed(1) : 0}%;background:${c ?? "var(--productor)"}"></em></i></div>`).join("")}</figure>`;
  }

  // Línea de un solo año: puntos [["MM-DD", valor]]; al pasar el cursor o el dedo se lee cada semana
  const W = 340, H = 150, L = 4, R = 10, T = 22, B = 40, EJE = 20;   // B deja lugar a la etiqueta del mínimo sobre el eje
  const lectura = (p, pre) => `${tx("Semana del", "Week of")} ${fecha(p[0])}: <b>${pre}${p[1].toFixed(2)}</b>`;
  function linea(titulo, pts, pre) {
    if (!pts || pts.length < 3) return "";
    const v = pts.map(p => p[1]), mn = Math.min(...v), mx = Math.max(...v), h = (mx - mn) * 0.1 || 1;
    const x = i => L + i * (W - L - R) / (pts.length - 1), y = q => T + (mx + h - q) / (mx - mn + 2 * h) * (H - T - B);
    const xy = pts.map((p, i) => [+x(i).toFixed(1), +y(p[1]).toFixed(1)]), u = xy.length - 1;
    const iMx = v.indexOf(mx), iMn = v.indexOf(mn);
    const etq = (i, dy) => { const a = xy[i][0] > W - 40 ? "end" : xy[i][0] < 40 ? "start" : "middle"; return `<text x="${xy[i][0]}" y="${xy[i][1] + dy}" text-anchor="${a}" class="v">${pre}${v[i].toFixed(2)}</text>`; };
    let ult = -9;
    const meses = pts.map((p, i) => { const m = p[0].slice(0, 2); if ((i && pts[i - 1][0].slice(0, 2) === m) || x(i) - ult < 44 || x(i) > W - 24) return ""; ult = x(i); return `<text x="${xy[i][0]}" y="${H - 4}">${(en() ? MES_EN : MES)[+m - 1]}</text>`; }).join("");
    return `<figure class="resp-graf" data-resp-linea='${JSON.stringify({ pts: pts.map(p => [p[0], +p[1].toFixed(3)]), xy, pre })}'><figcaption>${titulo}</figcaption>
      <div class="resp-lectura" translate="no">${lectura(pts[u], pre)}</div>
      <svg viewBox="0 0 ${W} ${H}" role="img" translate="no" aria-label="${tx("Precio por semana: mínimo", "Weekly price: low")} ${pre}${mn.toFixed(2)}, ${tx("máximo", "high")} ${pre}${mx.toFixed(2)}, ${tx("último", "latest")} ${pre}${v[u].toFixed(2)}">
        <line x1="${L}" x2="${W - R}" y1="${H - EJE}" y2="${H - EJE}" class="eje"/>
        <polyline points="${xy.map(p => p.join(",")).join(" ")}"/>
        ${etq(iMx, -7)}${etq(iMn, 15)}${meses}
        <line class="guia" x1="${xy[u][0]}" x2="${xy[u][0]}" y1="${T - 8}" y2="${H - EJE}"/><circle cx="${xy[u][0]}" cy="${xy[u][1]}" r="4.5"/>
      </svg></figure>`;
  }
  // Columnas por mes (12 valores); se resalta el mes más alto
  function meses(titulo, serie, textos) {
    const mx = Math.max(...serie) || 1, i = serie.indexOf(mx);
    return `<figure class="resp-graf"><figcaption>${titulo}</figcaption><div class="resp-meses" translate="no" role="img" aria-label="${tx("Mes más alto", "Highest month")}: ${(en() ? MES_EN : MES)[i]}">${serie.map((v, j) =>
      `<span class="${j === i ? "alto" : ""}" title="${(en() ? MES_EN : MES)[j]}: ${textos[j]}"><i style="height:${Math.max(2, v / mx * 100).toFixed(0)}%"></i>${(en() ? MES_EN : MES)[j]}</span>`).join("")}</div></figure>`;
  }

  // (id null = fila que no se puede tocar, p. ej. una ciudad)
  // Lista corta de estados con uno o dos lados (les falta / les sobra). lados: [[título, [[id, nombre, valor, texto, color]]]]
  const lado = {};
  function ranking(id, lados) {
    lados = lados.filter(l => l[1].length);
    if (!lados.length) return "";
    const act = Math.min(lado[id] ?? 0, lados.length - 1);
    return `<div class="ranking" data-ranking="${id}"><div class="rank-lados" role="group">${lados.length > 1 ? lados.map(([t], i) => `<button type="button" data-lado="${i}" aria-pressed="${i === act}">${t}</button>`).join("") : `<b>${lados[0][0]}</b>`}</div>${lados.map(([, filas], i) => {
      const mx = Math.max(...filas.map(f => Math.abs(f[2]))) || 1;
      return `<div class="rank-filas"${i === act ? "" : " hidden"}>${filas.slice(0, 5).map(([fid, n, v, t, c]) => `<${fid == null ? 'div class="fila-r"' : `button type="button" data-estado="${fid}"`}><span>${n}</span><i><em style="width:${Math.max(2, Math.abs(v) / mx * 100).toFixed(0)}%;background:${c}"></em></i><b>${t}</b></${fid == null ? "div" : "button"}>`).join("")}</div>`; }).join("")}</div>`;
  }
  document.addEventListener("click", ev => {
    const b = ev.target.closest?.("[data-lado]"), r = b?.closest(".ranking");
    if (!r) return;
    lado[r.dataset.ranking] = +b.dataset.lado;
    r.querySelectorAll("[data-lado]").forEach(x => x.setAttribute("aria-pressed", String(x === b)));
    r.querySelectorAll(".rank-filas").forEach((x, i) => { x.hidden = i !== +b.dataset.lado; });
  });

  // Leyenda de una línea: título, tira de colores con sus rangos y qué significa cada extremo
  const tira = (titulo, tramos, izq, der, pie = "") => `<h4>${titulo}</h4><div class="tira">${tramos.map(([t, c]) => `<span><i style="background:${c}"></i>${t}</span>`).join("")}</div><div class="tira-ext"><span>${izq}</span><span>${der}</span></div>${pie}`;

  function leer(ev) {
    const f = ev.target.closest?.("[data-resp-linea]"), svg = f?.querySelector("svg");
    if (!svg || !svg.contains(ev.target)) return;
    const { pts, xy, pre } = JSON.parse(f.dataset.respLinea), r = svg.getBoundingClientRect(), px = (ev.clientX - r.left) / r.width * W;
    const i = ev.type === "pointerout" ? xy.length - 1 : xy.reduce((a, p, j) => Math.abs(p[0] - px) < Math.abs(xy[a][0] - px) ? j : a, 0);
    const c = svg.querySelector("circle"), g = svg.querySelector(".guia");
    c.setAttribute("cx", xy[i][0]); c.setAttribute("cy", xy[i][1]); g.setAttribute("x1", xy[i][0]); g.setAttribute("x2", xy[i][0]);
    f.querySelector(".resp-lectura").innerHTML = lectura(pts[i], pre);
  }
  ["pointermove", "pointerdown", "pointerout"].forEach(e => document.addEventListener(e, leer));

  // Secciones de un mismo tema bajo un encabezado; si ninguna aplica al producto, no se pinta nada
  function tema(titulo, ...secciones) {
    const h = secciones.filter(s => s && s.trim()).join("");
    return h ? `<div class="tema"><h3 class="tema-titulo">${titulo}</h3>${h}</div>` : "";
  }
  window.Respuesta = { bloque, barras, linea, meses, ranking, tira, tema, mes: i => (en() ? MES_EN : MES)[i], fecha };
})();
