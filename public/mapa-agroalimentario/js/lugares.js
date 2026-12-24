// ============================================================================
// Las mismas preguntas del mapa de México, contestadas para otros lugares: países con regiones (EE. UU., Canadá, España…),
// Latinoamérica y el mundo. Cada lugar muestra solo las preguntas que sus datos pueden contestar:
//   abasto    siempre · exportar siempre (comercio con México) · precios EE. UU., Canadá y países con precio en la UE
//   viene     EE. UU. (pronóstico de 8 semanas del USDA)
// El detalle sale de Subnacional.detalle / Latam.detalle, en secciones cerradas (js/secciones.js).
// ============================================================================
(function () {
  const MX = "484";
  const fmt = n => Math.round(n).toLocaleString("es-MX");
  const fmtT = t => t >= 1e6 ? (t / 1e6).toFixed(2) + " Mt" : t >= 1e3 ? fmt(t / 1e3) + " mil t" : fmt(t) + " t";
  const pct = s => s > 0 && s < 0.001 ? "<0.1%" : s < 1 && s > 0.99 ? (Math.floor(s * 1000) / 10).toFixed(1) + "%" : s > 0 && s < 0.01 ? (s * 100).toFixed(1) + "%" : (s * 100).toFixed(0) + "%";
  const usdM = miles => { const v = miles * 1000; return v >= 1e9 ? "US$" + (v / 1e9).toFixed(2) + " mil M" : v >= 1e6 ? "US$" + fmt(v / 1e6) + " M" : v > 0 ? "< US$1 M" : "—"; };
  const us2 = v => "US$" + v.toFixed(2);
  const signo = s => (s > 0 ? "+" : s < 0 ? "−" : "±") + Math.abs(Math.round(s * 100)) + "%";
  const veces = r => (r < 10 ? r.toFixed(1) : fmt(r)) + " veces";
  const y = a => a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + " y " + a.at(-1);
  const R_ = () => window.Respuesta, S = (id, h, r) => window.Seccion.envolver(id, h, r);
  const AZUL = "var(--c-exc)", VERDE = "var(--productor)", GRIS = "var(--suave)", NARANJA = "var(--c-importa)";
  const color = r => r < 0.5 ? "var(--c-def)" : r < 1 ? "var(--c-med)" : r < 2 ? GRIS : r < 10 ? AZUL : "var(--c-gran)";

  const cu = c => c === "GR" ? "EL" : c;   // la Comisión Europea usa EL para Grecia
  const hayUE = c => Object.values(window.PRECIOS_UE?.productos ?? {}).some(p => p[cu(c)]);
  // Preguntas que se pueden contestar en el lugar, con el texto de cada una
  function preguntas(region, pais) {
    if (region === "mx") return { abasto: "¿Dónde sobra y dónde falta?", precios: "¿A cuánto se vende?", exportar: "¿Conviene mandarlo fuera?", viene: "¿Habrá más o menos oferta?" };
    if (region !== "sub") return { abasto: "¿Dónde sobra y dónde falta?", exportar: "¿A quién le puede vender México?" };
    const q = { abasto: "¿Dónde sobra y dónde falta?" };
    if (pais === "US" || pais === "CA" || hayUE(pais)) q.precios = "¿A cuánto se vende?";
    q.exportar = "¿Cuánto le compra a México?";
    if (pais === "US") q.viene = "¿Qué precio se espera?";
    return q;
  }

  const cabeza = (nombre, volver) => `<div class="cabeza-estado"><span>Estás viendo <b>${nombre}</b></span><button class="btn" type="button" data-volver>${volver === "el mundo" ? "Volver al mundo" : `Volver a ${volver}`}</button></div>`;
  const accesoTxt = (k, iso) => { const a = window.Acceso?.celda(k, iso); return a ? `${Acceso.etiqueta(a)} <span>Entrada del producto mexicano:</span> <span${Acceso.tn()}>${Acceso.arancel(a) ?? ""}</span>` : ""; };

  // ======================= País con regiones =======================
  function subAbasto(R, id) {
    const d = Subnacional.datos(), P = R.P, C = R.C, nom = Subnacional.nombre(R.k).toLowerCase(), D = Subnacional.detalle(R);
    if (id) {
      const f = R.filas.find(x => x.id === id), dif = f.prod - f.demanda, otras = Math.max(0, f.demanda - f.prod - f.imp);
      const items = f.auto >= 1 ? [["Cosecha", f.prod, fmtT(f.prod), VERDE], ["Consumo", f.demanda, fmtT(f.demanda), GRIS]]
        : [["Cosecha propia", f.prod, fmtT(f.prod), VERDE], ...(f.imp > 0 ? [["Llega de otros países (estimado)", f.imp, fmtT(f.imp), NARANJA]] : []), ...(otras > f.demanda * 0.01 ? [["Llega del resto del país (estimado)", otras, fmtT(otras), AZUL]] : [])];
      return cabeza(f.nombre, d.pais) + R_().bloque({
        titulo: !(f.prod > 0) ? `${f.nombre} no registra producción de ${nom}` : f.auto >= 2 ? `${f.nombre} produce ${veces(f.auto)} lo que consume de ${nom}`
          : f.auto >= 1 ? `${f.nombre} produce lo que consume de ${nom}` : `${f.nombre} cubre ${pct(f.auto)} de su consumo de ${nom}`,
        sub: f.auto >= 1 ? "El excedente sale al resto del país o al extranjero." : "La diferencia tiene que llegar del resto del país o de fuera.",
        cifras: [[fmtT(f.prod), f.estimado ? "produce (estimado)" : "produce"], [fmtT(f.demanda), "consume"], [fmtT(Math.abs(dif)), dif >= 0 ? "le sobran" : "le faltan"]],
        grafica: R_().barras(f.auto >= 1 ? "Cosecha y consumo, al año" : "De dónde se abastece", items),
        notas: ["Su consumo se calcula con su población y el consumo promedio del país."]
      }) + R_().tema("Detalle", S("ent_portafolio", Subnacional.portafolioHTML(id), "Qué produce, qué consume y qué importa"));
    }
    const falta = R.filas.filter(f => f.demanda > 0 && f.auto < 1).length, N = R.filas.length, top = R.orden.slice(0, 3);
    const o = R.filas.map(f => ({ f, x: f.prod - f.demanda })).sort((a, b) => a.x - b.x), fila = ({ f, x }) => [f.id, f.nombre, x, fmtT(Math.abs(x)), color(f.auto)];
    return R_().bloque({
      titulo: !(P.nacional > 0) ? `${d.pais} no registra producción de ${nom}` : R.impConsumo >= 0.3 ? `${d.pais} importa ${pct(R.impConsumo)} de su consumo de ${nom}`
        : `En ${d.pais}, ${falta} de ${N} ${d.nivelPlural} no cubren su consumo de ${nom}`,
      sub: top.length ? `${y(top.map(f => f.nombre))} ${top.length > 1 ? "juntan" : "junta"} ${pct(top.reduce((s, f) => s + f.prod, 0) / P.nacional)} de la cosecha.` : "",
      cifras: [[fmtT(P.nacional), "produce al año"], [fmtT(R.consumo), "consume"], [C ? fmtT(R.imp) : "—", "importa"]],
      grafica: R_().barras("De la cosecha al consumo, al año", [["Cosecha", P.nacional, fmtT(P.nacional), VERDE], ...(C ? [["Entra de importación", R.imp, fmtT(R.imp), NARANJA], ["Sale a exportación", C.exp, fmtT(C.exp), AZUL]] : []), ["Consumo", R.consumo, fmtT(R.consumo), GRIS]]),
      notas: [R.reexporta ? "Importa más de lo que consume: una parte se vuelve a exportar." : "", Subnacional.confianzaHTML(R.k)]
    }) + (P.nota ? `<div class="nota">${P.nota}</div>` : "") +
      R_().ranking("sub-abasto", [["Les falta", o.filter(z => z.x < 0).map(fila)], ["Les sobra", o.filter(z => z.x > 0).reverse().map(fila)]]) +
      R_().tema("Producción y abasto", D.regiones, D.reparto, D.embarques, D.historia) + R_().tema("Fuentes y supuestos", D.metodo);
  }

  function subExportar(R) {
    const d = Subnacional.datos(), C = R.C, nom = Subnacional.nombre(R.k).toLowerCase(), D = Subnacional.detalle(R);
    if (!C) return R_().bloque({ titulo: `No hay datos de comercio de ${nom} para ${d.pais}`, sub: "FAOSTAT no lo reporta por separado." }) + R_().tema("Detalle", D.acceso);
    const tot = C.origenes?.reduce((s, o) => s + o[2], 0) || 0, parte = R.imp > 0 ? Math.min(1, R.desdeMX / R.imp) : 0;
    return R_().bloque({
      titulo: R.desdeMX > 0 ? `México le vende ${fmtT(R.desdeMX)} de ${nom}: ${pct(R.mxConsumo)} de lo que consume ${d.pais}` : R.imp > R.consumo * 0.02 ? `${d.pais} importa ${nom}, pero no le compra a México` : `${d.pais} casi no importa ${nom}`,
      sub: R.desdeMX > 0 ? `México aporta ${pct(parte)} de lo que importa.` : C.origenes?.length ? `Su primer proveedor es ${Subnacional.nombreOrigen(C.origenes[0])}.` : "",
      cifras: [[fmtT(R.imp), "importa al año"], [usdM(C.impUSD), "paga por importarlo"], [fmtT(C.exp), "exporta"]],
      grafica: C.origenes?.length ? R_().barras("A quién le compra", C.origenes.slice(0, 5).map(o => [Subnacional.nombreOrigen(o), o[2], `${fmtT(o[2])} · ${pct(o[2] / (tot || 1))}`, o[0] === MX ? VERDE : AZUL])) : "",
      notas: [accesoTxt(R.k, d.codigo), d.m49 && window.Mercado ? `<a href="#" class="enlace-mercado" data-mercado="${d.m49}">Ver todo lo que compra ${d.pais} →</a>` : ""]
    }) + R_().tema("Detalle del comercio", D.origenes, D.destinos, D.acceso, ...D.eua);
  }

  // Precio de mayoreo de EE. UU. por semana: se baja el archivo del producto al abrir la pregunta
  function euaPrecios(R, pintar) {
    const k = R.k, nom = Subnacional.nombre(k).toLowerCase(), U = window.PRECIOS_EUA?.productos?.[k], D = Subnacional.detalle(R), archivo = `data/mayoreo_eua_${k}.js`;
    if (window.MAYOREO_EUA_INDICE?.productos?.includes(k) && !window.MAYOREO_EUA?.productos?.[k]) window.Paleta.cargar(archivo, () => !!window.MAYOREO_EUA?.productos?.[k]).then(pintar).catch(() => {});
    const sem = window.MAYOREO_EUA?.productos?.[k] ? Graficos.semanalEua(k) : null, u = sem?.pts.at(-1), a4 = sem?.pts.at(-5), c = u && a4 ? u[1] / a4[1] - 1 : null;
    const anio = window.PRECIOS_EUA?.anio, un = sem?.kg ? "El kilo" : "La caja";
    const cifras = U?.precio ? [[us2(U.precio), `mayoreo, ${anio}`], [pct(U.mx?.parte ?? 0), "de las cotizaciones es de México"], ...(U.frontera?.precio ? [[us2(U.frontera.precio), `al cruzar la frontera, ${anio}`]] : [])] : [];
    const ciudades = U?.mercados ? Object.entries(U.mercados).sort((a, b) => b[1][0] - a[1][0]) : [], fila = ([n, [p]]) => [null, window.PRECIOS_EUA.mercados[n]?.nombre ?? n, p, us2(p), GRIS];
    return R_().bloque({
      titulo: u ? `${un} de ${nom} se vende en ${us2(u[1])} al mayoreo` : U?.precio ? `El kilo de ${nom} se vendió en ${us2(U.precio)} al mayoreo en ${anio}` : `El USDA no publica un precio de mayoreo de ${nom}`,
      sub: u ? `<span translate="no">${sem.nombre}</span><span>, origen ${sem.origen}, semana del</span> <span translate="no">${R_().fecha(u[0])}.</span> <span>${c == null ? "" : Math.abs(c) < 0.02 ? "Sin cambio en cuatro semanas." : `${c > 0 ? "Subió" : "Bajó"} ${pct(Math.abs(c))} en cuatro semanas.`}</span>` : "",
      cifras, grafica: sem?.pts.length > 2 ? R_().linea(`Mayoreo en Estados Unidos ${sem.anio}, US$ por ${sem.kg ? "kilo" : "caja"}`, sem.pts, "US$") : "",
      notas: [U?.precio ? "Precio al que revende el mayorista en las ciudades que cotiza el USDA." : ""]
    }) + R_().ranking("eua-precios", [["Ciudades más caras", ciudades.map(fila)], ["Más baratas", [...ciudades].reverse().map(fila)]]) + R_().tema("Detalle de precios", ...D.precios);
  }

  function canadaPrecios(R) {
    const d = window.PRECIOS_CANADA?.productos?.[R.k], nom = Subnacional.nombre(R.k).toLowerCase();
    if (!d) return R_().bloque({ titulo: `No hay precio de mayoreo de ${nom} en Canadá`, sub: "InfoHort no lo cotiza en Toronto ni en Montreal." });
    const mx = d.precioMX != null && d.nMX >= 10, p = mx ? d.precioMX : d.precioOtros ?? d.precio;
    return R_().bloque({
      titulo: mx ? `El kilo de ${nom} de México se vende en ${us2(p)} al mayoreo en Canadá` : `El kilo de ${nom} se vende en ${us2(p)} al mayoreo en Canadá`,
      sub: mx ? "Mediana del último año en Toronto y Montreal." : "Mediana del último año en Toronto y Montreal. No hubo suficiente producto mexicano para dar su precio.",
      cifras: [[mx ? us2(d.precioMX) : "—", "de México"], [d.precioOtros != null ? us2(d.precioOtros) : "—", "de otros países"], [pct(d.nMX / d.n), "de las cotizaciones es de México"]],
      grafica: R_().barras("Precio por kilo según el origen", d.rivales.filter(r => r[2] != null).slice(0, 5).map(([n, , v]) => [n, v, us2(v), n === "México" ? VERDE : AZUL]))
    }) + R_().tema("Detalle de precios", S("canada", PreciosCanada.html(R.k), PreciosCanada.resumen(R.k)));
  }

  function europaPrecios(R) {
    const d = Subnacional.datos(), P = window.PRECIOS_UE.productos[R.k] ?? {}, yo = P[cu(d.codigo)], nom = Subnacional.nombre(R.k).toLowerCase(), anio = window.PRECIOS_UE.anio;
    const nombre = iso => PreciosUE.nombre(iso), fr = window.PRECIOS_EUA?.productos?.[R.k]?.frontera?.precio;
    const otros = Object.entries(P).filter(([p]) => p !== cu(d.codigo)).sort((a, b) => b[1][2] - a[1][2]).slice(0, 4);
    if (!yo && !otros.length) return R_().bloque({ titulo: `No hay precio de ${nom} en ${d.pais}`, sub: "La Comisión Europea no lo publica." });
    return R_().bloque({
      titulo: yo ? `En ${d.pais} al productor le pagaron ${us2(yo[1])} por kilo de ${nom}` : `No hay precio de ${nom} en ${d.pais}`,
      sub: yo ? `Precio al salir de la empacadora, mediana de ${anio}.` : "Estos son los países europeos que sí lo publican.",
      cifras: yo ? [[us2(yo[1]), "por kilo"], ["€" + yo[0].toFixed(2), "por kilo, en euros"], ...(fr ? [[us2(fr), "México, en la frontera con EE. UU."]] : [])] : [],
      grafica: R_().barras(`Precio por kilo, ${anio}`, [...(yo ? [[d.pais, yo[1], us2(yo[1]), AZUL]] : []), ...otros.map(([p, v]) => [nombre(p), v[1], us2(v[1]), GRIS]), ...(fr ? [["México, en la frontera", fr, us2(fr), VERDE]] : [])])
    }) + R_().tema("Detalle de precios", S("europa", PreciosUE.html(R.k), PreciosUE.resumen(R.k)));
  }

  function euaViene(R, pintar) {
    const k = R.k, nom = Subnacional.nombre(k).toLowerCase(), D = Subnacional.detalle(R);
    if (!window.PRONOSTICO) { Embarques.cargar().then(pintar).catch(() => {}); return '<p class="sub">Cargando el pronóstico…</p>'; }
    const p = window.PRONOSTICO.productos?.[k], pr = p?.precio?.mayoreo ?? p?.precio?.frontera, lugar = p?.precio?.mayoreo ? "al mayoreo" : "en la frontera";
    const of = p?.oferta ?? {}, suma = g => (of[g] ?? []).reduce((a, b) => a + (b ?? 0), 0), tot = suma("eua") + suma("mx") + suma("imp");
    const S0 = window.PRONOSTICO.semanas[0], md = i => { const f = new Date(S0 + "T12:00:00"); f.setDate(f.getDate() + 7 * i); return `${String(f.getMonth() + 1).padStart(2, "0")}-${String(f.getDate()).padStart(2, "0")}`; };
    const barras = tot > 0 ? R_().barras("Embarques esperados en 8 semanas", [["Estados Unidos", suma("eua"), GRIS], ["México", suma("mx"), VERDE], ["Otros países", suma("imp"), AZUL]].filter(x => x[1] > 0).map(([n, v, c]) => [n, v, `${fmtT(v)} · ${pct(v / tot)}`, c])) : "";
    const detalle = R_().tema("Detalle de lo que viene", D.pronostico, D.embarques);
    const ult = pr?.serie[1].filter(v => v != null).at(-1), fut = pr ? pr.p50.map((v, h) => [md(pr.ultima + h + 1), v]).filter(z => z[1] != null) : [], fin = fut.at(-1)?.[1];
    if (ult && fin) {
      const c = fin / ult - 1, err = pr.mape?.at(-1), dudoso = err != null && Math.abs(c) < err;   // el cambio no supera el error habitual
      return R_().bloque({
        titulo: Math.abs(c) < 0.03 ? `En 8 semanas el kilo de ${nom} seguiría cerca de ${us2(fin)}` : `En 8 semanas el kilo de ${nom} ${dudoso ? (c > 0 ? "podría subir" : "podría bajar") : c > 0 ? "subiría" : "bajaría"} de ${us2(ult)} a ${us2(fin)}`,
        sub: `Precio ${lugar} en Estados Unidos, según años anteriores y las últimas semanas.`,
        cifras: [[us2(ult), "última semana"], [us2(fin), "en 8 semanas"], ...(err != null ? [["±" + Math.round(err * 100) + "%", "se equivoca en promedio"]] : [])],
        grafica: R_().linea("Precio esperado por semana, US$ por kilo", fut, "US$") + barras,
        notas: [dudoso ? "El cambio esperado es menor que el error habitual: puede quedar igual o ir al revés." : "", "No anticipa heladas, plagas ni cambios de aranceles. Úsalo como orientación."]
      }) + detalle;
    }
    return R_().bloque({
      titulo: tot > 0 ? `Se esperan ${fmtT(tot)} de ${nom} en las próximas 8 semanas` : `No hay historia suficiente para pronosticar ${nom}`,
      sub: tot > 0 ? (suma("mx") > 0 ? `${pct(suma("mx") / tot)} llegaría de México. No hay historia suficiente para pronosticar el precio.` : "No hay historia suficiente para pronosticar el precio.") : "", grafica: barras,
      notas: [tot > 0 ? "Es lo que se embarcó en esas semanas en años anteriores, ajustado por el nivel reciente. Solo cuenta lo que reporta el USDA." : ""]
    }) + detalle;
  }

  // ======================= Latinoamérica y el mundo =======================
  const zona = () => Latam.esGlobal() ? "el mundo" : "Latinoamérica";
  function latAbasto(R, id) {
    const nom = Latam.nombre(R.k).toLowerCase(), { T, mx, orden } = R, D = Latam.detalle(R);
    if (id) {
      const f = R.filas.find(x => x.id === id), n = Latam.nombrePais(Latam.datos().paises[id]);
      if (!f) return cabeza(n, zona()) + R_().bloque({ titulo: `FAOSTAT no reporta ${nom} en ${n}`, sub: "" }) + R_().tema("Detalle", S("ent_portafolio", Latam.portafolioHTML(id), "Sus demás productos"));
      const dif = f.prod - f.disp;
      return cabeza(n, zona()) + R_().bloque({
        titulo: !(f.prod > 0) ? `${n} no registra producción de ${nom}` : f.auto >= 2 ? `${n} produce ${veces(f.auto)} lo que consume de ${nom}` : f.auto >= 1 ? `${n} produce lo que consume de ${nom}` : `${n} cubre ${pct(f.auto)} de su consumo de ${nom}`,
        sub: f.prod > 0 ? `Es el lugar ${f.lugar} de ${orden.length} productores, con ${pct(f.prod / T.prod)} del total.` : "Todo lo que consume llega de fuera.",
        cifras: [[fmtT(f.prod), "produce"], [fmtT(f.disp), "consume"], [fmtT(Math.abs(dif)), dif >= 0 ? "le sobran" : "le faltan"]],
        grafica: R_().barras("De la cosecha al consumo, al año", [["Cosecha", f.prod, fmtT(f.prod), VERDE], ["Entra de importación", f.imp, fmtT(f.imp), NARANJA], ["Sale a exportación", f.exp, fmtT(f.exp), AZUL], ["Queda para consumo", f.disp, fmtT(f.disp), GRIS]])
      }) + R_().tema("Detalle", S("ent_portafolio", Latam.portafolioHTML(id), "Todos sus productos"), Latam.historiaHTML(R.k, id));
    }
    const con = R.filas.filter(f => f.pob > 1e6 && f.disp > 0), falta = con.filter(f => f.auto < 1);
    const o = con.map(f => ({ f, x: f.prod - f.disp })).sort((a, b) => a.x - b.x), fila = ({ f, x }) => [f.id, f.nombre, x, fmtT(Math.abs(x)), color(f.auto)];
    return R_().bloque({
      titulo: `A ${falta.length} de ${con.length} países no les alcanza su propia producción de ${nom}`,
      sub: mx?.prod > 0 ? (mx.lugar === 1 ? `México es el primer productor, con ${pct(mx.prod / T.prod)} del total.` : `${orden[0].nombre} produce ${pct(orden[0].prod / T.prod)} del total; México es el lugar ${mx.lugar}.`) : orden[0] ? `${orden[0].nombre} produce ${pct(orden[0].prod / T.prod)} del total.` : "",
      cifras: [[fmtT(T.prod), "se producen al año"], [mx ? pct(mx.prod / T.prod) : "—", "produce México"], [usdM(T.expUSD), "se exportan"]],
      grafica: R_().barras("Quién produce más", orden.slice(0, 5).map(f => [f.nombre, f.prod, fmtT(f.prod), f.id === MX ? VERDE : AZUL])),
      notas: ["El consumo de cada país es su cosecha más lo que importa menos lo que exporta. Países de más de un millón de habitantes."]
    }) + R_().ranking("lat-abasto", [["Les falta", o.filter(z => z.x < 0).map(fila)], ["Les sobra", o.filter(z => z.x > 0).reverse().map(fila)]]) +
      R_().tema("Producción y abasto", D.productores, D.oferta, D.historia) + R_().tema("Fuentes y supuestos", D.metodo);
  }

  function latExportar(R, id) {
    const nom = Latam.nombre(R.k).toLowerCase(), { T, mx } = R, D = Latam.detalle(R), cerrado = c => window.Acceso?.celda(R.k, Latam.datos().paises[c]?.iso)?.estado === "cerrado";
    const nombre = c => Latam.nombrePais(Latam.datos().paises[c]), opp = R.opp ? Object.entries(R.opp).filter(([c, o]) => o.libreUSD > 0 && !cerrado(c)).sort((a, b) => b[1].libreUSD - a[1].libreUSD) : [];
    const exp = [...R.filas].filter(f => f.expUSD > 0).sort((a, b) => b.expUSD - a.expUSD);
    if (id) {
      const f = R.filas.find(x => x.id === id), n = nombre(id), o = R.opp?.[id];
      const flujos = Latam.flujos(R.k), compras = flujos.filter(x => x[1] === id).sort((a, b) => b[2] - a[2]), ventas = flujos.filter(x => x[0] === id).sort((a, b) => b[3] - a[3]);
      const gC = compras.length ? R_().barras("A quién le compra", compras.slice(0, 5).map(x => [Latam.nombreNodo(x[0]), x[2], fmtT(x[2]), x[0] === MX ? VERDE : AZUL])) : "";
      const gV = ventas.length ? R_().barras("A quién le vende", ventas.slice(0, 5).map(x => [Latam.nombreNodo(x[1]), x[3], usdM(x[3]), x[1] === MX ? VERDE : AZUL])) : "";
      if (id === MX || !o) return cabeza(n, zona()) + R_().bloque({
        titulo: f?.expUSD > 0 ? `${n} exporta ${usdM(f.expUSD)} de ${nom}` : `${n} casi no comercia ${nom}`, sub: f?.expUSD > 0 ? `Es ${pct(f.expUSD / (T.expUSD || 1))} de lo que se exporta.` : "",
        cifras: f ? [[fmtT(f.exp), "exporta"], [f.exp > 0 ? us2(f.expUSD / f.exp) : "—", "por kilo exportado"], [fmtT(f.imp), "importa"]] : [], grafica: gV || gC
      }) + R_().tema("Detalle", S("ent_socios", `<h3>Con quién comercia</h3>${Latam.sociosHTML(id, R.k).replace(/<(\/?)h3>/g, "<$1h4>")}`, "Clientes y proveedores"));
      return cabeza(n, zona()) + R_().bloque({
        titulo: o.parteMX > 0.005 ? `${n} trae de México ${pct(o.parteMX)} de lo que importa de ${nom}` : `${n} no le compra ${nom} a México`,
        sub: cerrado(id) ? "Hoy su mercado está cerrado para el producto mexicano." : `Compra ${usdM(o.libreUSD)} al año a otros países.`,
        cifras: [[usdM(f.impUSD), "importa al año"], [us2(o.precio), "paga por kilo"], [pct(o.parteMX), "es de México"]], grafica: gC,
        notas: [accesoTxt(R.k, Latam.datos().paises[id]?.iso), window.Mercado ? `<a href="#" class="enlace-mercado" data-mercado="${id}">Ver todo lo que compra ${n} →</a>` : ""]
      }) + R_().tema("Detalle", S("ent_socios", `<h3>Con quién comercia</h3>${Latam.sociosHTML(id, R.k).replace(/<(\/?)h3>/g, "<$1h4>")}`, "Clientes y proveedores"));
    }
    // Países Bajos y Bélgica compran para revender a Europa: están en la lista, pero no son el titular
    const top = opp.find(([c]) => c !== "528" && c !== "56") ?? opp[0];
    // si el proveedor no está en la vista (p. ej. un país africano en Latinoamérica) solo hay código: no se nombra
    const pr = top?.[1].principal ? Latam.nombreNodo(top[1].principal) : "", principal = /^\d*$/.test(pr) ? "" : pr;
    return R_().bloque({
      titulo: top ? `${nombre(top[0])} es donde más ${nom} puede ganar México` : mx?.expUSD > 0 ? `México exporta ${usdM(mx.expUSD)} de ${nom}` : `México casi no exporta ${nom}`,
      sub: top ? `Compra ${usdM(top[1].libreUSD)} al año a otros países${principal ? `, sobre todo a ${principal}` : ""}.` : "",
      cifras: [[usdM(mx?.expUSD ?? 0), "exporta México"], [pct((mx?.expUSD ?? 0) / (T.expUSD || 1)), "de lo que se exporta"], [mx?.exp > 0 ? us2(mx.expUSD / mx.exp) : "—", "por kilo exportado"]],
      grafica: R_().barras("Quién exporta más, en valor", exp.slice(0, 5).map(f => [f.nombre, f.expUSD, usdM(f.expUSD), f.id === MX ? VERDE : AZUL])),
      notas: ["Los países con el mercado cerrado al producto mexicano no se cuentan. Países Bajos y Bélgica compran sobre todo para revender a Europa: por eso no van en el titular."]
    }) + R_().ranking("lat-opp", [["Mercados por ganar", opp.map(([c, o]) => [c, nombre(c), o.libreUSD, usdM(o.libreUSD), AZUL])], ["Ya le compran a México", Object.entries(R.opp ?? {}).filter(([, o]) => o.parteMX > 0.005).map(([c, o]) => [c, nombre(c), R.filas.find(f => f.id === c).impUSD * o.parteMX]).sort((a, b) => b[2] - a[2]).map(([c, n, v]) => [c, n, v, usdM(v), VERDE])]]) +
      (window.Mercado ? Mercado.selectorHTML() : "") + R_().tema("Detalle del comercio", D.oportunidades, D.rutas, D.exportadores, D.importadores) + R_().tema("Precios y requisitos", D.europa, D.acceso);
  }

  // HTML de una pregunta; pintar() la vuelve a pedir cuando llega un archivo diferido
  function html(q, region, k, sel, pintar) {
    if (region === "sub") {
      const R = Subnacional.calcular(k), c = Subnacional.datos().codigo, f = sel && R.filas.find(x => x.id === sel);
      const aviso = f && q !== "abasto" ? cabeza(f.nombre, Subnacional.datos().pais) + '<p class="sub">Este dato solo existe para todo el país.</p>' : "";
      if (q === "abasto") return subAbasto(R, f ? sel : null);
      if (q === "precios") return aviso + (c === "US" ? euaPrecios(R, pintar) : c === "CA" ? canadaPrecios(R) : europaPrecios(R));
      if (q === "viene") return aviso + euaViene(R, pintar);
      return aviso + subExportar(R);
    }
    const R = Latam.calcular(k);
    return q === "exportar" ? latExportar(R, sel) : latAbasto(R, sel);
  }
  window.Lugares = { preguntas, html };
})();
