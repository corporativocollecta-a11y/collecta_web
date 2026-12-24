// ============================================================================
// Paleta del mapa (tokens de css/styles.css, cambian con el tema), carga diferida de contornos
// y utilidades comunes de dibujo: coropletas, rutas con brillo y puntos de origen.
// ============================================================================
(function () {
  // Etiquetas del USDA en inglés (empaques y orígenes de importación) → español para la vista en español.
  // En la vista en inglés se dejan como vienen.
  const USDA_ES = [
    [/\bcontainers with lids\b/gi, "envases con tapa"], [/\bcups with lids\b/gi, "vasos con tapa"], [/\bclamshells?\b/gi, "envases clamshell"],
    [/\bcartons\b/gi, "cajas"], [/\bcarton\b/gi, "caja"], [/\bflats\b/gi, "charolas"], [/\bloose\b/gi, "a granel"],
    [/\btray pack\b/gi, "en charola"], [/\b(\d+) layer\b/gi, "de $1 capas"], [/\bsacks\b/gi, "costales"], [/\bbags\b/gi, "bolsas"],
    [/\bcrates\b/gi, "rejas"], [/\bcontainers\b/gi, "envases"], [/\bbushel\b/gi, "bushel"], [/\bbunched\b/gi, "en manojo"],
    [/\bCentral America\b/g, "Centroamérica"], [/\bSouth America\b/g, "Sudamérica"], [/\bPeru\b/g, "Perú"], [/\bBrazil\b/g, "Brasil"],
    [/\bMexico\b/g, "México"], [/\bCanada\b/g, "Canadá"], [/\bNetherlands\b/g, "Países Bajos"], [/\bSpain\b/g, "España"],
    [/\bMorocco\b/g, "Marruecos"], [/\bDominican Republic\b/g, "República Dominicana"], [/\bNew Zealand\b/g, "Nueva Zelanda"],
    [/\bSouth Africa\b/g, "Sudáfrica"], [/\bItaly\b/g, "Italia"], [/\bFrance\b/g, "Francia"], [/\bJapan\b/g, "Japón"], [/\bKorea\b/g, "Corea"],
    [/ And /g, " y "], [/^Asparagus$/i, "espárrago"], [/^Eggplant$/i, "berenjena"], [/^Grapes$/i, "uva"], [/^Strawberries$/i, "fresa"],
    [/^Broccoli$/i, "brócoli"], [/^Pears$/i, "pera"], [/^Avocados$/i, "aguacate"], [/^Oranges$/i, "naranja"],
    [/^Potatoes$/i, "papa"], [/^Onions, Dry$/i, "cebolla"], [/^Cucumbers$/i, "pepino"], [/^Apples$/i, "manzana"], [/^Carrots$/i, "zanahoria"],
    [/^Grapefruit$/i, "toronja"], [/^Bananas$/i, "plátano"], [/^Mangoes$/i, "mango"]
  ];
  // Productos cuyo precio rural (SIAP) no es comparable con el de mayoreo o consumidor: otra variedad u otra presentación.
  // Ahí "de cada $100, cuánto llega al productor" engañaría, así que no se calcula y se explica.
  const precioNoComparable = {
    pera: "El mayoreo (SNIIM) y el consumidor (PROFECO) son de pera D'Anjou, casi toda importada; el precio rural es de pera criolla nacional.",
    durazno: "El mayoreo y el consumidor son de durazno amarillo de primera; el precio rural mezcla criollo y durazno para industria.",
    nuez: "El precio al consumidor es de nuez pelada en mitades; el rural y el de mayoreo son de nuez con cáscara.",
    maiz_blanco: "El precio al consumidor es de tortilla de maíz: de 1 kg de grano salen cerca de 1.5 kg de tortilla, con molienda, gas y mano de obra de por medio.",
    trigo: "El precio al consumidor es de harina de trigo empacada; el rural es de grano.",
    arroz: "El precio rural es de arroz palay (con cáscara); el mayoreo y el consumidor son de arroz pulido: de 1 kg de palay salen cerca de 0.72 kg de pulido."
  };
  // Frontera (USDA) contra mayoreo nacional (SNIIM): productos donde se cotizan tipos distintos y no se puede decir qué
  // canal deja más, y productos donde el mayoreo mezcla variedades (la comparación sirve, pero se avisa)
  const exportarNoComparable = {
    chile: "En la frontera se cotiza pimiento morrón y en México se promedian jalapeño, serrano, morrón y poblano: no se puede decir qué canal deja más.",
    lechuga: "En la frontera se cotiza lechuga iceberg y en México romana y orejona: no se puede decir qué canal deja más."
  };
  const exportarMezcla = {
    jitomate: "En la frontera se cotiza saladette; el mayoreo de México promedia saladette y bola.",
    limon: "En la frontera se cotiza limón persa; el mayoreo de México promedia persa y mexicano."
  };
  const usdaES = s => s == null || document.documentElement.lang === "en" ? s : USDA_ES.reduce((x, [re, r]) => x.replace(re, r), String(s));

  let cache = null;
  const tokens = () => {
    if (cache) return cache;
    const c = getComputedStyle(document.documentElement), v = n => c.getPropertyValue(n).trim();
    return (cache = {
      sin: v("--c-sin"), def: v("--c-def"), med: v("--c-med"), auto: v("--c-auto"), exc: v("--c-exc"), gran: v("--c-gran"),
      neutro: v("--c-neutro"), i4: v("--c-imp-alta"), borde: v("--c-borde"), sel: v("--c-sel"), importa: v("--c-importa"),
      ruta: v("--c-ruta"), e: [1, 2, 3, 4, 5].map(i => v("--c-e" + i))   // e = escala de una sola dirección (azules)
    });
  };
  const refrescar = () => { cache = null; };

  const auto = r => { const t = tokens(); return r == null || r <= 0.001 ? t.sin : r < 0.5 ? t.def : r < 1 ? t.med : r < 2 ? t.auto : r < 10 ? t.exc : t.gran; };
  const imp = r => { const t = tokens(); return r <= 0.001 ? t.sin : r < 0.2 ? t.neutro : r < 0.4 ? t.med : r < 0.6 ? t.def : t.i4; };
  const rel = r => { const t = tokens(); return r == null ? t.sin : r < 0.5 ? t.def : r < 0.85 ? t.med : r <= 1.15 ? t.neutro : r <= 2 ? t.exc : t.gran; };

  // Carga un script de datos una sola vez (funciona también sin servidor, con file://)
  const cargas = {};
  function cargar(src, listo) {
    if (listo()) return Promise.resolve();
    return (cargas[src] ??= new Promise((ok, mal) => {
      const s = document.createElement("script");
      s.src = src + (window.VERSIONES?.[src] ? "?v=" + window.VERSIONES[src] : ""); s.onload = () => ok(); s.onerror = () => { delete cargas[src]; mal(new Error("No se pudo cargar " + src)); };
      document.head.appendChild(s);
    }));
  }
  const geoRegiones = cc => cargar(`data/geo/${cc.toLowerCase()}.js`, () => !!window.GEO_SUB?.[cc]).then(() => window.GEO_SUB[cc]);
  const geoPaises = () => cargar("data/geo/paises.js", () => !!window.GEO_PAISES).then(() => window.GEO_PAISES);

  function panel(mapa, nombre, z) {
    if (!mapa.getPane(nombre)) mapa.createPane(nombre).style.zIndex = z;
    return nombre;
  }

  // Territorios coloreados; op: { color(id) → color o null (sin datos), seleccionado, tooltip(id), clic(id) }
  function coropletas(mapa, capa, geo, op) {
    const t = tokens(), pane = panel(mapa, "territorios", 350);
    const L = window.L.geoJSON(geo, {
      pane,
      filter: f => op.color(f.properties.id) != null,
      style: f => {
        const sel = f.properties.id === op.seleccionado;
        return { fillColor: op.color(f.properties.id), fillOpacity: sel ? 1 : 0.92, color: sel ? t.sel : t.borde,
          weight: sel ? 2.4 : 0.7, opacity: 1, className: "territorio" };
      },
      onEachFeature: (f, capaF) => {
        capaF.bindTooltip(() => op.tooltip(f.properties.id), { sticky: true });
        capaF.on({
          click: () => op.clic(f.properties.id),
          mouseover: () => { capaF.setStyle({ weight: 2, color: t.sel }); capaF.bringToFront(); },
          mouseout: () => L.resetStyle(capaF)
        });
      }
    });
    L.addTo(capa);
    return L;
  }

  // Ruta curva: halo tenue + trazo fino animado (sentido origen → destino)
  function ruta(capa, pts, color, grosor, tooltip) {
    const pane = "overlayPane";
    window.L.polyline(pts, { pane, color, weight: grosor * 3 + 3, opacity: 0.13, lineCap: "round", interactive: false }).addTo(capa);
    const l = window.L.polyline(pts, { pane, color, weight: grosor, opacity: 0.9, lineCap: "round", className: "ruta-flujo" });
    if (tooltip) l.bindTooltip(tooltip, { sticky: true });
    return l.addTo(capa);
  }
  // Punto de origen con brillo y etiqueta
  function origen(capa, lat, lon, texto, color) {
    return window.L.marker([lat, lon], {
      icon: window.L.divIcon({ className: "origen", iconSize: null,
        html: `<i style="--c:${color}"></i>${texto ? `<span>${texto}</span>` : ""}` }),
      interactive: false
    }).addTo(capa);
  }
  // Burbuja de volumen (opcional sobre las coropletas): círculo hueco
  function volumen(capa, lat, lon, radio) {
    const t = tokens();
    return window.L.circleMarker([lat, lon], { radius: radio, color: t.sel, weight: 1.2, opacity: 0.8, fillColor: t.sel, fillOpacity: 0.08, interactive: false }).addTo(capa);
  }

  window.Paleta = { usdaES, precioNoComparable, exportarNoComparable, exportarMezcla, tokens, refrescar, auto, imp, rel, cargar, geoRegiones, geoPaises, coropletas, ruta, origen, volumen };
})();
