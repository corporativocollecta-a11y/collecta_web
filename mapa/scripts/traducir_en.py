# -*- coding: utf-8 -*-
"""Genera data/traduccion_en.js: tabla de plantillas español -> inglés para js/idioma.js.

Cada plantilla usa "@" para nombres (productos, países, meses...) y "#" para cifras; el runtime los
sustituye EN ORDEN, así que cada traducción debe conservar exactamente la misma secuencia de @/#.
Entrada: data/fuentes/plantillas_es.json. Uso: python scripts/traducir_en.py
"""
import json
import re
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENTRADA = os.path.join(RAIZ, "data", "fuentes", "plantillas_es.json")
SALIDA = os.path.join(RAIZ, "data", "traduccion_en.js")

T = {}

# ---------------------------------------------------------------------------
# Lote 1
# ---------------------------------------------------------------------------
T.update({
    "\"Importado\" = parte estimada de su consumo que llega del extranjero.": "\"Imported\" = estimated share of its consumption that comes from abroad.",
    "# @ y @ en # comunidades autónomas": "# @ and @ in # autonomous communities",
    "# @ y @ en # departamentos": "# @ and @ in # departments",
    "# @ y @ en # estados": "# @ and @ in # states",
    "# @ y @ en # estados y territorios": "# @ and @ in # states and territories",
    "# @ y @ en # países": "# @ and @ in # countries",
    "# @ y @ en # prefecturas": "# @ and @ in # prefectures",
    "# @ y @ en # provincias": "# @ and @ in # provinces",
    "# @ y @ en # provincias y territorios": "# @ and @ in # provinces and territories",
    "# @ y @ en # regiones": "# @ and @ in # regions",
    "# @ y @ en # voivodatos": "# @ and @ in # voivodeships",
    "# @ y @, de la parcela al plato": "# @ and @, from field to plate",
    "# Mt · importa #%": "# Mt · imports #%",
    "# años": "# years",
    "# de # comunidades autónomas con cifra oficial publicada. Producción por provincia de la estadística anual de superficies y producciones del MAPA, sumada por comunidad autónoma, sin estimaciones propias (salvo el @ de @, tomado de FAOSTAT).": "# of # autonomous communities with an officially published figure. Production by province from MAPA's annual area and production statistics, summed by autonomous community, with no in-house estimates (except @ from @, taken from FAOSTAT).",
    "# de # departamentos con cifra oficial publicada. @ no publica producción de @ y @ por departamento: la producción nacional de FAOSTAT # se reparte según la superficie de cada cultivo por departamento del Mapa de Cobertura Vegetal y Uso de la Tierra # del MAGA (estimado). Algunos cultivos solo tienen superficie en grupo (@, cítricos, deciduos, musáceas). Población: estimaciones del INE para #": "# of # departments with an officially published figure. @ does not publish @ and @ production by department: FAOSTAT # national production is allocated by each crop's area per department from MAGA's Land Cover and Land Use Map # (estimated). Some crops only have group-level area (@, citrus, deciduous fruit, musaceae). Population: INE estimates for #",
    "# de # departamentos con cifra oficial publicada. Censo Agropecuario Nacional # del INE: producción en toneladas métricas por departamento publicada por el INE (año agrícola ## cifras preliminares). @ no tiene producción censada. Banano y @: producción de FAOSTAT # repartida según el censo (estimado), porque el censo no capta la mayor parte del banano de exportación. Población: proyecciones del INE para # (base Censo #).": "# of # departments with an officially published figure. INE National Agricultural Census #: production in metric tons by department published by INE (## crop year, preliminary figures). @ has no census production. Banana and @: FAOSTAT # production allocated by the census (estimated), because the census does not capture most export bananas. Population: INE projections for # (Census # base).",
    "# de # departamentos con cifra oficial publicada. Evaluaciones Agropecuarias Municipales (EVA): producción oficial por municipio sumada por departamento, sin estimaciones propias. Población: proyecciones DANE (Censo #) publicadas en TerriData.": "# of # departments with an officially published figure. Municipal Agricultural Evaluations (EVA): official production by municipality summed by department, with no in-house estimates. Population: DANE projections (Census #) published in TerriData.",
    "# de # departamentos con cifra oficial publicada. Producción @-@ por región del boletín El Agro en Cifras del MIDAGRI (cifras preliminares), sin estimaciones propias. @ incluye @ @, como el departamento del INEI.": "# of # departments with an officially published figure. @-@ production by region from MIDAGRI's El Agro en Cifras bulletin (preliminary figures), with no in-house estimates. @ includes @ @, as does the INEI department.",
    "# de # entidades cubren su propia demanda.\n      Excedente sin mercado asignado (industria, merma o sub-registro): # mil t.": "# of # states cover their own demand.\n      Surplus with no assigned market (processing, shrink or under-reporting): #k t.",
    "# de # entidades cubren su propia demanda.\n      Excedente sin mercado asignado (industria, merma o sub-registro): # t.": "# of # states cover their own demand.\n      Surplus with no assigned market (processing, shrink or under-reporting): # t.",
    "# de # estados con cifra oficial publicada. Producción Agrícola Municipal (PAM) del IBGE: cifras oficiales por estado, sin estimaciones propias (salvo la @, reportada en miles de frutos).": "# of # states with an officially published figure. IBGE Municipal Agricultural Production (PAM): official figures by state, with no in-house estimates (except @, reported in thousands of fruits).",
    "# de # estados con cifra oficial publicada. Producción de mercado fresco de USDA NASS. NASS reserva muchas cifras estatales: el resto del total nacional se reparte según la superficie del Censo Agropecuario # (marcado como estimado).": "# of # states with an officially published figure. Fresh-market production from USDA NASS. NASS withholds many state figures: the rest of the national total is allocated by area from the Census of Agriculture # (marked as estimated).",
    "# de # estados y territorios con cifra oficial publicada. Producción del año fiscal ## (@ a @) por estado, del ABS con cifras de Hort Innovation, sin estimaciones propias. Población residente estimada al # de @ de #": "# of # states and territories with an officially published figure. Fiscal year ## production (@ to @) by state, from ABS with Hort Innovation figures, with no in-house estimates. Estimated resident population as of # @ #",
    "# de # prefecturas con cifra oficial publicada. Cosecha # por prefectura del MAFF. El MAFF solo encuesta las prefecturas productoras principales de cada cultivo: el resto del total nacional se reparte entre las demás según su población (estimado).": "# of # prefectures with an officially published figure. # harvest by prefecture from MAFF. MAFF only surveys the main producing prefectures for each crop: the rest of the national total is allocated among the others by population (estimated).",
    "# de # provincias con cifra oficial publicada. @ no publica producción agrícola por provincia (la ENA es solo nacional): la producción nacional # (ENA del INEC o, si no la publica, FAOSTAT) se reparte según la superficie cosechada o en producción de cada provincia en el Censo Agropecuario # (estimado). Población del Censo #": "# of # provinces with an officially published figure. @ does not publish crop production by province (the ENA is national only): national production # (INEC's ENA or, if not published, FAOSTAT) is allocated by each province's harvested or producing area in the Agricultural Census # (estimated). Population from Census #",
    "# de # provincias con cifra oficial publicada. @ y @: producción publicada por provincia (CBS #NED). Las demás @ (incluidas las de invernadero) y la @ y la @: cosecha nacional de CBS repartida entre provincias según la superficie de cada cultivo en el censo agrícola (CBS #ned), marcada como estimada. Berries, @ y @: toneladas de FAOSTAT # repartidas igual. Población de CBS.": "# of # provinces with an officially published figure. @ and @: production published by province (CBS #NED). Other @ (including greenhouse) and @ and @: CBS national harvest allocated among provinces by each crop's area in the agricultural census (CBS #ned), marked as estimated. Berries, @ and @: FAOSTAT # tonnes allocated the same way. Population from CBS.",
    "# de # provincias con cifra oficial publicada. @: producción publicada por provincia (Eurostat apro_cpshr, datos de Statbel). Demás productos: producción nacional de FAOSTAT # repartida entre provincias según la superficie del grupo de cultivos en la encuesta de estructura de las explotaciones # (bajo vidrio, aire libre, frutales de pepita, de hueso, berries); marcada como estimada. Población de Eurostat.": "# of # provinces with an officially published figure. @: production published by province (Eurostat apro_cpshr, Statbel data). Other products: FAOSTAT # national production allocated among provinces by crop-group area in the farm structure survey # (under glass, open field, pome fruit, stone fruit, berries); marked as estimated. Population from Eurostat.",
    "# de # provincias con cifra oficial publicada. Producción # por provincia (# il) del sistema MEDAS de TÜİK, sumada por producto del mapa, sin estimaciones propias. Población del registro ADNKS.": "# of # provinces with an officially published figure. # production by province (# il) from TÜİK's MEDAS system, summed by map product, with no in-house estimates. Population from the ADNKS register.",
    "# de # provincias con cifra oficial publicada. Producción oficial por provincia (시도) de la Encuesta de producción de cultivos: cosecha # para @, @ y @; # para los demás (último año con todas las provincias). Población registrada a @ de #": "# of # provinces with an officially published figure. Official production by province (시도) from the Crop Production Survey: # harvest for @, @ and @; # for the rest (latest year with all provinces). Registered population as of @ #",
    "# de # provincias con cifra oficial publicada. Producción por provincia de la ESPAC del INEC (monocultivo más asociado), sin estimaciones propias. Población proyectada por el INEC al # de @.": "# of # provinces with an officially published figure. Production by province from INEC's ESPAC (monoculture plus intercropped), with no in-house estimates. Population projected by INEC as of # @.",
    "# de # provincias y territorios con cifra oficial publicada. Producción total por provincia de Statistics Canada, campo más invernadero. Donde una cifra provincial está suprimida por confidencialidad, el resto del total nacional se reparte según la superficie (marcado como estimado).": "# of # provinces and territories with an officially published figure. Total production by province from Statistics Canada, field plus greenhouse. Where a provincial figure is suppressed for confidentiality, the rest of the national total is allocated by area (marked as estimated).",
    "# de # regiones con cifra oficial publicada. @ publica por región la superficie de frutales y @, no la producción: la producción nacional de FAOSTAT # se reparte según la superficie oficial de cada región (estimado). @ y tomate industrial con producción oficial por región (INE #/#). Población del Censo #": "# of # regions with an officially published figure. @ publishes fruit and @ area by region, not production: FAOSTAT # national production is allocated by each region's official area (estimated). @ and processing tomato have official production by region (INE #/#). Population from Census #",
    "# de # regiones con cifra oficial publicada. Producción # por región (periferia, NUTS #) de la Encuesta Agrícola Anual de ELSTAT (resultados finales), sin estimaciones propias. Población de Eurostat.": "# of # regions with an officially published figure. # production by region (periphery, NUTS #) from ELSTAT's Annual Agricultural Survey (final results), with no in-house estimates. Population from Eurostat.",
    "# de # regiones con cifra oficial publicada. Producción anual por región de la Philippine Statistics Authority (suma de trimestres), sin estimaciones propias. Población del Censo de Población #": "# of # regions with an officially published figure. Annual production by region from the Philippine Statistics Authority (sum of quarters), with no in-house estimates. Population from the Census of Population #",
    "# de # regiones con cifra oficial publicada. Producción cosechada por región de la Statistique agricole annuelle (Agreste), sin estimaciones propias. Incluye las regiones de ultramar. Población de Eurostat.": "# of # regions with an officially published figure. Harvested production by region from the Statistique agricole annuelle (Agreste), with no in-house estimates. Includes overseas regions. Population from Eurostat.",
    "# de # regiones con cifra oficial publicada. Producción cosechada por región del ISTAT (campo e invernadero), sin estimaciones propias. Población residente al # de @.": "# of # regions with an officially published figure. Harvested production by region from ISTAT (field and greenhouse), with no in-house estimates. Resident population as of # @.",
    "# de # regiones con cifra oficial publicada. Producción por región NUTS II (versión #) del INE de @, sin estimaciones propias. Las @ no se incluyen porque el INE solo las publica a nivel nacional. Población residente estimada del INE.": "# of # regions with an officially published figure. Production by NUTS II region (version #) from INE @, with no in-house estimates. @ are not included because INE only publishes them at the national level. Estimated resident population from INE.",
    "# de # regiones con cifra oficial publicada. Stats NZ publica por región la superficie de frutales y @, no la producción: la producción nacional de FAOSTAT # se reparte según la superficie oficial de cada región (encuesta # cuando existe; censo agropecuario # para los demás cultivos). Todo es estimado. Población estimada al # de @ de #": "# of # regions with an officially published figure. Stats NZ publishes fruit and @ area by region, not production: FAOSTAT # national production is allocated by each region's official area (# survey where available; # agricultural census for other crops). All figures are estimated. Estimated population as of # @ #",
    "# de # voivodatos con cifra oficial publicada. Cosecha oficial por voivodato del GUS (año más reciente, #), sin estimaciones propias. Solo @ y @: el GUS no publica las @ por especie y voivodato.": "# of # voivodeships with an officially published figure. Official harvest by voivodeship from GUS (most recent year, #), with no in-house estimates. Only @ and @: GUS does not publish @ by species and voivodeship.",
    "# kg/persona/año": "# kg/person/year",
    "# mil M": "#B",
    "# mil t": "#k t",
    "# mil t · $#/#": "#k t · $#/#",
    "# mil t · MX ##": "#k t · MX ##",
    "# mil t · importa #%": "#k t · imports #%",
    "# municipios producen @; los # primeros concentran el #%.": "# municipalities produce @; the top # account for #%.",
    "# países con datos": "# countries with data",
    "# países con datos · FAO suma banano (#) y @ macho (#).": "# countries with data · FAO combines banana (#) and @ plantain (#).",
    "# países con datos · La partida FAO # agrupa @ y achicoria.": "# countries with data · FAO item # groups @ and chicory.",
    "# países con datos · La partida FAO # agrupa @, calabaza y otras cucurbitáceas.": "# countries with data · FAO item # groups @, squash and other cucurbits.",
    "# países con datos · La partida FAO # agrupa @.": "# countries with data · FAO item # groups @.",
    "# t · importa #%": "# t · imports #%",
    "$# de cada $#": "$# of every $#",
    "$# mil M": "$#B",
    "$# por kg": "MX$# per kg",
    "$#/kg por McAllen": "MX$#/kg via McAllen",
    "$#/kg por Nogales": "MX$#/kg via Nogales",
    "% de cotizaciones": "% of price quotes",
    "% de los días-reporte en que cada origen surtió a sus centrales (frecuencia, no volumen).": "% of report days on which each origin supplied its wholesale markets (frequency, not volume).",
    "% nac.": "% nat.",
    "% nacional": "% national",
    "% total": "% total",
    "(#% del año).": "(#% of the year).",
    "(#% del año).\n        Mayoreo más barato en": "(#% of the year).\n        Cheapest wholesale in",
    "(#% del precio de llegada) ·": "(#% of the landed price) ·",
    "(#% del promedio)": "(#% of average)",
    "(#% del promedio) · Mazatlán:": "(#% of average) · Mazatlán:",
    "(#%).\n      \n      Hay más producto disponible que el consumo oficial: excedente para merma, industria o inventario.\n      Cambia la base en": "(#%).\n      \n      More product is available than official consumption: surplus goes to shrink, processing or inventory.\n      Change the baseline in",
    "(#%).\n      La producción pasó de # Mt (#) a # Mt (#%).\n      Con el consumo oficial, el modelo muestra un faltante que no se cubrió con importaciones: el mercado interno recibió menos producto.\n      Cambia la base en": "(#%).\n      Production went from # Mt (#) to # Mt (#%).\n      Using official consumption, the model shows a shortfall not covered by imports: the domestic market received less product.\n      Change the baseline in",
    "(#%).\n      La producción pasó de # Mt (#) a # Mt (#%).\n      Hay más producto disponible que el consumo oficial: excedente para merma, industria o inventario.\n      Cambia la base en": "(#%).\n      Production went from # Mt (#) to # Mt (#%).\n      More product is available than official consumption: surplus goes to shrink, processing or inventory.\n      Change the baseline in",
    "(#%).\n      La producción pasó de # mil t (#) a # mil t (#%).\n      Con el consumo oficial, el modelo muestra un faltante que no se cubrió con importaciones: el mercado interno recibió menos producto.\n      Cambia la base en": "(#%).\n      Production went from #k t (#) to #k t (#%).\n      Using official consumption, the model shows a shortfall not covered by imports: the domestic market received less product.\n      Change the baseline in",
    "(#%).\n      La producción pasó de # mil t (#) a # mil t (#%).\n      Hay más producto disponible que el consumo oficial: excedente para merma, industria o inventario.\n      Cambia la base en": "(#%).\n      Production went from #k t (#) to #k t (#%).\n      More product is available than official consumption: surplus goes to shrink, processing or inventory.\n      Change the baseline in",
    "($#) y más caro en": "($#) and most expensive in",
    "($#). El precio no sigue a la cosecha nacional (r = #): influyen importaciones, almacenamiento, calidad o exportación.": "($#). Price does not track the national harvest (r = #): imports, storage, quality or exports play a role.",
    "($#). El precio sigue claramente a la cosecha (r = #): sube cuando la producción nacional baja.": "($#). Price clearly tracks the harvest (r = #): it rises when national production falls.",
    "($#). Relación moderada entre cosecha y precio (r = #).": "($#). Moderate relationship between harvest and price (r = #).",
    "(consumo aparente #)\n        · población # M (CONAPO #)": "(apparent consumption #)\n        · population #M (CONAPO #)",
    "(datos #): consumo anual per cápita por producto (se indica la página de cada ficha), producción de referencia y": "(# data): annual per capita consumption by product (the page of each product sheet is cited), reference production and",
    "(est.)": "(est.)",
    "(integrado: cierre #)": "(integrated: # year-end close)",
    "(oficial, Panorama p. #)\n        · población # M (CONAPO #)": "(official, Panorama p. #)\n        · population #M (CONAPO #)",
    "(vía Data @): población # por entidad.": "(via Data @): # population by state.",
    ", corresponde a acopio, intermediación, empaque y margen comercial.": ", corresponds to aggregation, intermediation, packing and trade margin.",
    ", extraída por posición de cada etiqueta de mes y validada (los # meses suman #%).": ", extracted from the position of each month label and validated (the # months add up to #%).",
    ", la comparación internacional de FAOSTAT. Los paneles se ocultan con ‹ › para dejar el mapa completo. Todas las cifras vienen de fuentes oficiales.": ", the international FAOSTAT comparison. Panels collapse with ‹ › to show the full map. All figures come from official sources.",
    ".\n        \n        Supone exportación proporcional a la cosecha e importación pareja en el año.": ".\n        \n        Assumes exports proportional to the harvest and imports spread evenly over the year.",
    ".\n          Mayoreo SNIIM $# · consumidor PROFECO $# (mediana #).": ".\n          SNIIM wholesale $# · PROFECO consumer $# (median #).",
    ".\n        @ tiene excedente (#×): una oportunidad de abasto.": ".\n        @ has a surplus (#×): a sourcing opportunity.",
    ".\n        Este producto se almacena (frigorífico o bodega), por lo que parte de la cosecha abastece meses posteriores.\n        Supone exportación proporcional a la cosecha e importación pareja en el año.": ".\n        This product is stored (cold storage or warehouse), so part of the harvest supplies later months.\n        Assumes exports proportional to the harvest and imports spread evenly over the year.",
    ". @ tiene menos de la mitad del mercado en": ". @ has less than half of the market in",
    ":\n          ahorro de": ":\n          savings of",
    ": @ # por provincia de Eurostat; demás productos de FAOSTAT # repartidos por la superficie de la encuesta de explotaciones # (estimado); población de Eurostat al # de @ de # y comercio de FAOSTAT.": ": @ # by province from Eurostat; other products from FAOSTAT # allocated by area from the farm structure survey # (estimated); Eurostat population as of # @ # and FAOSTAT trade.",
    ": asignación de costo mínimo por distancia carretera aproximada (# × línea recta). Son estimaciones del modelo, no registros de movimiento.": ": least-cost allocation by approximate road distance (# × straight line). These are model estimates, not shipment records.",
    ": cosecha # de @ y @ por voivodato del GUS (Bank Danych Lokalnych).": ": # harvest of @ and @ by voivodeship from GUS (Bank Danych Lokalnych).",
    ": cosecha # por prefectura del Ministerio de Agricultura (MAFF, vía e-Stat); las prefecturas no encuestadas reciben el resto nacional según población (estimado).": ": # harvest by prefecture from the Ministry of Agriculture (MAFF, via e-Stat); non-surveyed prefectures receive the national remainder by population (estimated).",
    ": cosecha mensual (Panorama) contra precio mensual de mayoreo (SNIIM) y consumidor (PROFECO); r = correlación de Pearson\n          entre % de cosecha y precio. La cobertura mensual supone exportación proporcional a la cosecha e importación pareja, y no considera almacenamiento.\n          El escenario de escalonamiento acerca cada mes al promedio (#%) y estima el precio con la pendiente observada precio–cosecha (solo si r ≤ #).": ": monthly harvest (Panorama) versus monthly wholesale (SNIIM) and consumer (PROFECO) prices; r = Pearson correlation\n          between harvest % and price. Monthly coverage assumes exports proportional to the harvest and even imports, and does not account for storage.\n          The staggering scenario brings each month closer to the average (#%) and estimates the price with the observed price–harvest slope (only if r ≤ #).",
    ": déficit no cubierto por producción nacional, ingresando por Nuevo Laredo.": ": deficit not covered by national production, entering through Nuevo Laredo.",
    ": exportación e importación en toneladas y USD por país y fracción arancelaria (integrado: # producto fresco).": ": exports and imports in tonnes and USD by country and tariff line (integrated: # fresh product).",
    ": gasto y consumo de alimentos en hogares, para ajustar consumo por región.": ": household food spending and consumption, used to adjust consumption by region.",
    ": población municipal, escalada con el crecimiento de su entidad.": ": municipal population, scaled by the growth of its state.",
    ": precio al público por producto, presentación, tipo de comercio y estado (integrado: # ≈# mil registros de @ y @ frescas a granel; mediana por kg). La muestra está dominada por supermercados (~#% de los registros); para chile y @ se excluyen variedades que no están en la muestra de mayoreo (habanero, de árbol, macho, etc.).": ": retail price by product, presentation, store type and state (integrated: # ≈#k records of fresh bulk @ and @; median per kg). The sample is dominated by supermarkets (~#% of records); for chili and @, varieties not in the wholesale sample are excluded (habanero, de árbol, macho, etc.).",
    ": precio diario de mayoreo por variedad, estado de origen y central de abasto (integrado: # # centrales, calidad primera). El origen es el punto de embarque reportado (p. ej. \"CDMX\" = reenvío desde la CEDA).": ": daily wholesale price by variety, state of origin and wholesale market (integrated: # # markets, first quality). Origin is the reported shipping point (e.g. \"CDMX\" = reshipped from CEDA).",
    ": precios de mayoreo en centrales de abasto (origen/destino).": ": wholesale prices at wholesale markets (origin/destination).",
    ": producción # (provisional) por región de la Statistique agricole annuelle de Agreste, incluidas las regiones de ultramar; población de Eurostat.": ": # production (provisional) by region from Agreste's Statistique agricole annuelle, including overseas regions; Eurostat population.",
    ": producción # por provincia (# il) del sistema MEDAS de TÜİK, población # del registro ADNKS y comercio de FAOSTAT.": ": # production by province (# il) from TÜİK's MEDAS system, # population from the ADNKS register and FAOSTAT trade.",
    ": producción # por provincia (@, @ y @ #) de la Encuesta de producción de cultivos de Estadística de Corea (KOSIS), población registrada de @ de # y comercio de FAOSTAT.": ": # production by province (@, @ and @ #) from Statistics Korea's Crop Production Survey (KOSIS), registered population as of @ # and FAOSTAT trade.",
    ": producción # por provincia (sumada por comunidad autónoma) de la estadística de superficies y producciones del MAPA (provisional; patata #), población del INE al # de @ de # y comercio de FAOSTAT. @ de @: producción de FAOSTAT.": ": # production by province (summed by autonomous community) from MAPA's area and production statistics (provisional; potato #), INE population as of # @ # and FAOSTAT trade. @ from @: FAOSTAT production.",
    ": producción # por provincia de CBS StatLine (@ y @ publicadas; @ de invernadero y campo, @, @ y @ repartidas por superficie de cada cultivo), población de CBS al # de @ de # y comercio de FAOSTAT.": ": # production by province from CBS StatLine (@ and @ published; greenhouse and field @, @, @ and @ allocated by each crop's area), CBS population as of # @ # and FAOSTAT trade.",
    ": producción # por provincia de Statistics Canada (@, @ de campo, invernadero y @; cifras suprimidas repartidas según superficie), población estimada # y comercio de FAOSTAT.": ": # production by province from Statistics Canada (@, field @, greenhouse and @; suppressed figures allocated by area), # population estimate and FAOSTAT trade.",
    ": producción # por provincia de la ESPAC del INEC y proyección de población # del INEC.": ": # production by province from INEC's ESPAC and INEC # population projection.",
    ": producción # por región (periferia) de la Encuesta Agrícola Anual de ELSTAT (último año publicado), población de Eurostat al # de @ de # y comercio de FAOSTAT.": ": # production by region (periphery) from ELSTAT's Annual Agricultural Survey (latest published year), Eurostat population as of # @ # and FAOSTAT trade.",
    ": producción # por región NUTS II (versión #) de las estadísticas de producción vegetal del INE de @ (@, @ y tomate para industria; las @ solo tienen dato nacional), población estimada # del INE y comercio de FAOSTAT.": ": # production by NUTS II region (version #) from the crop production statistics of INE @ (@, @ and processing tomato; @ only have national data), INE # population estimate and FAOSTAT trade.",
    ": producción # por región de la Philippine Statistics Authority (OpenSTAT) y Censo de Población #": ": # production by region from the Philippine Statistics Authority (OpenSTAT) and Census of Population #",
    ": producción ## por estado del ABS (Australian Agriculture: Horticulture, cifras de Hort Innovation) y población del ABS a @ de #": ": ## production by state from ABS (Australian Agriculture: Horticulture, Hort Innovation figures) and ABS population as of @ #",
    ": producción @-@ # por región del boletín \"El Agro en Cifras\" del MIDAGRI (preliminar), población # del INEI y comercio de FAOSTAT.": ": @-@ # production by region from MIDAGRI's \"El Agro en Cifras\" bulletin (preliminary), INEI # population and FAOSTAT trade.",
    ": producción cosechada # por región del ISTAT (campo e invernadero), población residente al # de @ de # del ISTAT y comercio de FAOSTAT.": ": # harvested production by region from ISTAT (field and greenhouse), resident population as of # @ # from ISTAT and FAOSTAT trade.",
    ": producción de FAOSTAT # repartida por departamento según la superficie del Mapa de Cobertura y Uso de la Tierra # del MAGA (El Agro en Cifras #; estimado), población estimada # del INE y comercio de FAOSTAT.": ": FAOSTAT # production allocated by department using area from MAGA's Land Cover and Land Use Map # (El Agro en Cifras #; estimated), INE # population estimate and FAOSTAT trade.",
    ": producción nacional # de la Encuesta Nacional Agropecuaria del INEC (o FAOSTAT) repartida por provincia según la superficie del Censo Agropecuario # (estimado), población del Censo # y comercio de FAOSTAT.": ": national production # from INEC's Encuesta Nacional Agropecuaria (or FAOSTAT) allocated by province using area from the Agricultural Census # (estimated), population from Census # and FAOSTAT trade.",
    ": producción nacional de FAOSTAT # repartida por región (# consejos regionales) según la superficie de frutales y @ de la encuesta agropecuaria # y el censo agropecuario # de Stats NZ (estimado), población estimada # de Stats NZ y comercio de FAOSTAT.": ": FAOSTAT # national production allocated by region (# regional councils) using fruit and @ area from the # agricultural survey and # agricultural census of Stats NZ (estimated), Stats NZ # population estimate and FAOSTAT trade.",
    ": producción oficial por estado de la Producción Agrícola Municipal (PAM) # del IBGE, población estimada # del IBGE (API SIDRA) y comercio de FAOSTAT.": ": official production by state from IBGE's Municipal Agricultural Production (PAM) #, IBGE # population estimate (SIDRA API) and FAOSTAT trade.",
    ": producción oficial por municipio de las Evaluaciones Agropecuarias Municipales (EVA) # del Ministerio de Agricultura y la UPRA (datos.gov.co), sumada por departamento; población de las proyecciones # del DANE (publicadas por el DNP en TerriData) y comercio de FAOSTAT.": ": official production by municipality from the Municipal Agricultural Evaluations (EVA) # of the Ministry of Agriculture and UPRA (datos.gov.co), summed by department; population from DANE's # projections (published by DNP in TerriData) and FAOSTAT trade.",
    ": producción por departamento del Censo Agropecuario Nacional # del INE (año agrícola ## preliminar; banano y @ de FAOSTAT repartidos según el censo), proyecciones de población # del INE y comercio de FAOSTAT.": ": production by department from INE's National Agricultural Census # (## crop year, preliminary; banana and @ from FAOSTAT allocated by the census), INE # population projections and FAOSTAT trade.",
    ": producción por estado de USDA NASS Quick Stats # (mercado fresco; donde NASS reserva el dato, reparto con la superficie del Censo Agropecuario #), población # del Census Bureau y comercio de FAOSTAT, incluida la exportación de @ a @ Precios de mayoreo # de USDA AMS Market News: # mercados terminales y precio FOB del producto mexicano en los cruces de Nogales, McAllen y Otay Mesa.": ": production by state from USDA NASS Quick Stats # (fresh market; where NASS withholds the figure, allocated by Census of Agriculture # area), # population from the Census Bureau and FAOSTAT trade, including exports from @ to @ Wholesale prices # from USDA AMS Market News: # terminal markets and FOB price of Mexican product at the Nogales, McAllen and Otay Mesa border crossings.",
    ": producción, superficie, exportación e importación (t y USD) y población de # países de América Latina y el Caribe, año # desde las descargas masivas de la región Américas. Para comparar países se usa FAOSTAT también para @, cuyas cifras pueden diferir de las del SIAP. El comercio bilateral viene de la matriz detallada de comercio de FAOSTAT: salidas de países latinoamericanos según el exportador y llegadas desde fuera de la región según el importador. La vista": ": production, area, exports and imports (t and USD) and population of # Latin American and Caribbean countries, year #, from the bulk downloads for the Americas region. To compare countries, FAOSTAT is also used for @, whose figures may differ from SIAP's. Bilateral trade comes from FAOSTAT's detailed trade matrix: outflows from Latin American countries as reported by the exporter and inflows from outside the region as reported by the importer. The",
    ": se atribuye a entidades excedentarias en proporción a su excedente.": ": attributed to surplus states in proportion to their surplus.",
    ": superficie por región de @ (INE, ESH #) y frutales (catastros CIREN-ODEPA) para repartir la producción nacional de FAOSTAT # (estimado); @ y tomate industrial con producción oficial por región (INE #/#); población del Censo #": ": area by region of @ (INE, ESH #) and fruit orchards (CIREN-ODEPA cadastres) to allocate FAOSTAT # national production (estimated); @ and processing tomato with official production by region (INE #/#); population from Census #",
    ": superficie, volumen, rendimiento, precio medio rural y valor por cultivo, municipio, ciclo y modalidad. Datos abiertos:": ": area, volume, yield, average farm-gate price and value by crop, municipality, cycle and water regime. Open data:",
    "< #% de la mediana": "< #% of the median",
    "< #% de su consumo": "< #% of its consumption",
    "< #% de su demanda": "< #% of its demand",
    "< #% del mercado disponible": "< #% of the available market",
    "< #% del promedio": "< #% of average",
    "= población CONAPO × consumo per cápita. Por defecto se usa el": "= CONAPO population × per capita consumption. By default it uses",
    "= producción / demanda de la entidad. \"Abastece a N personas\" = producción ÷ consumo per cápita.": "= production / state demand. \"Supplies N people\" = production ÷ per capita consumption.",
    "> #% del mercado disponible": "> #% of the available market",
    "> #× el promedio": "> #× the average",
    "@\n        · consumo usado:": "@\n        · consumption used:",
    "@ (#%)": "@ (#%)",
    "@ (#%), @ (#%)": "@ (#%), @ (#%)",
    "@ (#%), @ (#%), @ (#%)": "@ (#%), @ (#%), @ (#%)",
    "@ (#%), @ (#%), @ (#%), @ (#%)": "@ (#%), @ (#%), @ (#%), @ (#%)",
    "@ (#%), @ (#%), @ (#%), @ (#%), @ (#%)": "@ (#%), @ (#%), @ (#%), @ (#%), @ (#%)",
    "@ (#%), @ (#%), @ (#%), @ (#%), @ (#%), @ (#%)": "@ (#%), @ (#%), @ (#%), @ (#%), @ (#%), @ (#%)",
    "@ (Malibrán)": "@ (Malibrán)",
    "@ (Pharr, Laredo…)": "@ (Pharr, Laredo…)",
    "@ (US$#/kg, @ #% del abasto) · @ (US$#/kg, @ #% del abasto) · @ (US$#/kg, @ #% del abasto) · @ (US$#/kg, @ #% del abasto). Precio mediano del año: US$#/kg.": "@ (US$#/kg, @ #% of supply) · @ (US$#/kg, @ #% of supply) · @ (US$#/kg, @ #% of supply) · @ (US$#/kg, @ #% of supply). Median price for the year: US$#/kg.",
    "@ (US$#/kg, @ #% del abasto) · @ (US$#/kg, @ #% del abasto) · @ (US$#/kg, @ #% del abasto). Precio mediano del año: US$#/kg.": "@ (US$#/kg, @ #% of supply) · @ (US$#/kg, @ #% of supply) · @ (US$#/kg, @ #% of supply). Median price for the year: US$#/kg.",
    "@ (US$#/kg, @ #% del abasto) · @ (US$#/kg, @ #% del abasto). Precio mediano del año: US$#/kg.": "@ (US$#/kg, @ #% of supply) · @ (US$#/kg, @ #% of supply). Median price for the year: US$#/kg.",
    "@ (US$#/kg, @ #% del abasto). Precio mediano del año: US$#/kg.": "@ (US$#/kg, @ #% of supply). Median price for the year: US$#/kg.",
    "@ (cítricos de @)": "@ (@ citrus)",
    "@ (noz)": "@ (noz)",
    "@ (sakız) y calabaza de pulpa (bal kabağı); sin la calabaza para semilla.": "@ (sakız) and flesh pumpkin (bal kabağı); excludes seed pumpkin.",
    "@ (seco y verde)": "@ (dried and green)",
    "@ (seco y verde) en @": "@ (dried and green) in @",
    "@ (witlof)": "@ (witlof)",
    "@ (zucchini), aire libre e invernadero; sin calabaza.": "@ (zucchini), open field and greenhouse; excludes squash.",
    "@ blanca (de tallo).": "White @ (stalk).",
    "@ casi no produce este producto: su consumo depende de importaciones.": "@ produces almost none of this product: its consumption depends on imports.",
    "@ con cáscara (SIAP). El SA no tiene subpartida propia: @ la reporta sobre todo en #/# ('nueces de nogal', con y sin cáscara) más #; incluye algo de @ de Castilla y mezcla @ con y sin cáscara. Precio PROFECO: @ en mitades a granel (sin cáscara).": "In-shell @ (SIAP). The HS has no subheading of its own: @ reports it mostly under #/# ('walnuts', in-shell and shelled) plus #; it includes some Castilla @ and mixes in-shell and shelled @. PROFECO price: bulk @ halves (shelled).",
    "@ con cáscara; el comercio de la FAO para @ no está en este mapa.": "In-shell @; FAO trade for @ is not on this map.",
    "@ coreano (chamoe)": "Korean @ (chamoe)",
    "@ de Castilla (nogal)": "Castilla @ (walnut)",
    "@ de invernadero.": "Greenhouse @.",
    "@ de riego y de temporal.": "Irrigated and rain-fed @.",
    "@ depende de importaciones en": "@ depends on imports for",
    "@ en @": "@ in @",
    "@ en @: diez años": "@ in @: ten years",
    "@ en diez años": "@ over ten years",
    "@ en diez años (FAOSTAT)": "@ over ten years (FAOSTAT)",
    "@ en el mundo": "@ worldwide",
    "@ es el primer productor de la región en": "@ is the region's top producer of",
    "@ es el primer productor del mundo en": "@ is the world's top producer of",
    "@ importa #% de lo que consume.": "@ imports #% of what it consumes.",
    "@ importa #% de lo que consume.\n          \n           @ le vende # Mt (US$# mil M), #% de su consumo.": "@ imports #% of what it consumes.\n          \n           @ supplies # Mt (US$#B), #% of its consumption.",
    "@ importa #% de lo que consume.\n          \n           @ le vende # mil t (US$# M), #% de su consumo.": "@ imports #% of what it consumes.\n          \n           @ supplies #k t (US$#M), #% of its consumption.",
    "@ importa #% de lo que consume.\n          \n           @ le vende # t (< US$# M), #% de su consumo.": "@ imports #% of what it consumes.\n          \n           @ supplies # t (< US$#M), #% of its consumption.",
    "@ importa #% de lo que consume.\n           Importa # Mt, más de lo que consume: parte de lo importado se reexporta.\n           @ le vende # mil t (US$# M), #% de su consumo.": "@ imports #% of what it consumes.\n           It imports # Mt, more than it consumes: part of the imports is re-exported.\n           @ supplies #k t (US$#M), #% of its consumption.",
    "@ importa #% de lo que consume.\n           Importa # mil t, más de lo que consume: parte de lo importado se reexporta.": "@ imports #% of what it consumes.\n           It imports #k t, more than it consumes: part of the imports is re-exported.",
    "@ importa #% de lo que consume.\n           Importa # mil t, más de lo que consume: parte de lo importado se reexporta.\n           @ le vende # mil t (US$# M), #% de su consumo.": "@ imports #% of what it consumes.\n           It imports #k t, more than it consumes: part of the imports is re-exported.\n           @ supplies #k t (US$#M), #% of its consumption.",
    "@ importa más de la mitad de lo que consume en": "@ imports more than half of what it consumes in",
    "@ importó # Mt; @ aportó": "@ imported # Mt; @ supplied",
    "@ importó # mil t; @ aportó": "@ imported #k t; @ supplied",
    "@ juntos, como la partida de comercio de la FAO (@ exporta mucha @).": "@ combined, as in the FAO trade item (@ exports a lot of @).",
    "@ juntos, como la partida de comercio de la FAO.": "@ combined, as in the FAO trade item.",
    "@ juntos, como la partida de la FAO.": "@ combined, as in the FAO item.",
    "@ le vende": "@ supplies",
    "@ no publica producción agrícola por provincia (la ENA es solo nacional): la producción nacional # (ENA del INEC o, si no la publica, FAOSTAT) se reparte según la superficie cosechada o en producción de cada provincia en el Censo Agropecuario # (estimado). Población del Censo #": "@ does not publish crop production by province (the ENA is national only): national production # (INEC's ENA or, if not published, FAOSTAT) is allocated by each province's harvested or producing area in the Agricultural Census # (estimated). Population from Census #",
    "@ no publica producción de @ y @ por departamento: la producción nacional de FAOSTAT # se reparte según la superficie de cada cultivo por departamento del Mapa de Cobertura Vegetal y Uso de la Tierra # del MAGA (estimado). Algunos cultivos solo tienen superficie en grupo (@, cítricos, deciduos, musáceas). Población: estimaciones del INE para #": "@ does not publish @ and @ production by department: FAOSTAT # national production is allocated by each crop's area per department from MAGA's Land Cover and Land Use Map # (estimated). Some crops only have group-level area (@, citrus, deciduous fruit, musaceae). Population: INE estimates for #",
    "@ o tomatillo (Physalis). No tiene fracción arancelaria propia (va dentro de # 'las demás @'), por lo que no hay exportación/importación oficial por producto; se asume comercio exterior nulo.": "@ or tomatillo (Physalis). It has no tariff line of its own (it falls under # 'other @'), so there are no official product-level exports/imports; foreign trade is assumed to be zero.",
    "@ para industria": "@ for processing",
    "@ para industria en @": "@ for processing in @",
    "@ para industria, @, @, @, berries, @, @": "@ for processing, @, @, @, berries, @, @",
    "@ produce todo lo que consume y exporta # mil t.": "@ produces all it consumes and exports #k t.",
    "@ produce todo lo que consume y exporta # mil t.\n          \n           @ le vende # mil t (US$# M), #% de su consumo.": "@ produces all it consumes and exports #k t.\n          \n           @ supplies #k t (US$#M), #% of its consumption.",
    "@ produce todo lo que consume y exporta # mil t.\n          \n           @ le vende # t (< US$# M), #% de su consumo.": "@ produces all it consumes and exports #k t.\n          \n           @ supplies # t (< US$#M), #% of its consumption.",
    "@ produce todo lo que consume y exporta # t.": "@ produces all it consumes and exports # t.",
    "@ produce todo lo que consume.": "@ produces all it consumes.",
    "@ publica por región la superficie de frutales y @, no la producción: la producción nacional de FAOSTAT # se reparte según la superficie oficial de cada región (estimado). @ y tomate industrial con producción oficial por región (INE #/#). Población del Censo #": "@ publishes fruit and @ area by region, not production: FAOSTAT # national production is allocated by each region's official area (estimated). @ and processing tomato have official production by region (INE #/#). Population from Census #",
    "@ rojo seco (건고추) y chile verde (풋고추), en peso fresco del chile verde y seco del rojo, como lo publica KOSIS.": "Dried red @ (건고추) and green chili (풋고추), in fresh weight for green chili and dry weight for red, as published by KOSIS.",
    "@ y @": "@ and @",
    "@ y @ se agrupan porque la FAO registra su comercio junto (partidas # # y #).": "@ and @ are grouped because FAO records their trade together (items # # and #).",
    "@ y @: producción publicada por provincia (CBS #NED). Las demás @ (incluidas las de invernadero) y la @ y la @: cosecha nacional de CBS repartida entre provincias según la superficie de cada cultivo en el censo agrícola (CBS #ned), marcada como estimada. Berries, @ y @: toneladas de FAOSTAT # repartidas igual. Población de CBS.": "@ and @: production published by province (CBS #NED). Other @ (including greenhouse) and @ and @: CBS national harvest allocated among provinces by each crop's area in the agricultural census (CBS #ned), marked as estimated. Berries, @ and @: FAOSTAT # tonnes allocated the same way. Population from CBS.",
    "@ y @; la grosella y la aronia no se incluyen.": "@ and @; currants and aronia are not included.",
    "@ y achicoria": "@ and chicory",
    "@ y achicoria (endibia)": "@ and chicory (endive)",
    "@ y dalandan": "@ and dalandan",
    "@ y nabo": "@ and turnip",
    "@ y pimiento": "@ and bell pepper",
    "@ · ABS ##": "@ · ABS ##",
    "@ · ABS Australian Agriculture: Horticulture ## (Hort Innovation), ABS población #-@# FAOSTAT": "@ · ABS Australian Agriculture: Horticulture ## (Hort Innovation), ABS population #-@# FAOSTAT",
    "@ · Agreste SAA #": "@ · Agreste SAA #",
    "@ · Agreste SAA # (provisional), Eurostat población #-@# FAOSTAT": "@ · Agreste SAA # (provisional), Eurostat population #-@# FAOSTAT",
    "@ · CBS #": "@ · CBS #",
    "@ · CBS StatLine # (producción y superficie por provincia), CBS población #-@# FAOSTAT": "@ · CBS StatLine # (production and area by province), CBS population #-@# FAOSTAT",
    "@ · ELSTAT #": "@ · ELSTAT #",
    "@ · ELSTAT Encuesta Agrícola Anual # (superficies y producción), Eurostat población #-@# FAOSTAT": "@ · ELSTAT Annual Agricultural Survey # (area and production), Eurostat population #-@# FAOSTAT",
    "@ · EVA #": "@ · EVA #",
    "@ · EVA # (MinAgricultura/UPRA), DANE proyecciones de población # FAOSTAT": "@ · EVA # (MinAgricultura/UPRA), DANE population projections # FAOSTAT",
    "@ · Estadística de Corea, Encuesta de producción de cultivos ## (KOSIS), población registrada # FAOSTAT": "@ · Statistics Korea, Crop Production Survey ## (KOSIS), registered population # FAOSTAT",
    "@ · Eurostat (apro_cpshr # encuesta de explotaciones # población #-@#), FAOSTAT #": "@ · Eurostat (apro_cpshr # farm structure survey # population #-@#), FAOSTAT #",
    "@ · Eurostat / FAOSTAT #": "@ · Eurostat / FAOSTAT #",
    "@ · FAOSTAT #": "@ · FAOSTAT #",
    "@ · GUS": "@ · GUS",
    "@ · GUS Bank Danych Lokalnych (cosecha por voivodato), GUS población # FAOSTAT": "@ · GUS Bank Danych Lokalnych (harvest by voivodeship), GUS population # FAOSTAT",
    "@ · IBGE PAM #": "@ · IBGE PAM #",
    "@ · IBGE PAM # IBGE estimaciones de población # FAOSTAT": "@ · IBGE PAM # IBGE population estimates # FAOSTAT",
    "@ · INE @ #": "@ · INE @ #",
    "@ · INE @, Censo Agropecuario Nacional # (año agrícola ## preliminar); proyecciones de población INE #; FAOSTAT": "@ · INE @, National Agricultural Census # (## crop year, preliminary); INE population projections #; FAOSTAT",
    "@ · INE @, Estatísticas da produção vegetal #; INE población estimada #; FAOSTAT": "@ · INE @, Estatísticas da produção vegetal #; INE population estimate #; FAOSTAT",
    "@ · INE · CAN #": "@ · INE · CAN #",
    "@ · INEC ESPAC #": "@ · INEC ESPAC #",
    "@ · INEC ESPAC # INEC proyecciones de población # (base Censo #), FAOSTAT": "@ · INEC ESPAC # INEC population projections # (Census # base), FAOSTAT",
    "@ · INEC Encuesta Nacional Agropecuaria # y VI Censo Nacional Agropecuario # INEC Censo # FAOSTAT": "@ · INEC Encuesta Nacional Agropecuaria # and VI Censo Nacional Agropecuario # INEC Census # FAOSTAT",
    "@ · INEC · ENA #": "@ · INEC · ENA #",
    "@ · ISTAT #": "@ · ISTAT #",
    "@ · ISTAT coltivazioni # ISTAT población #-@# FAOSTAT": "@ · ISTAT coltivazioni # ISTAT population #-@# FAOSTAT",
    "@ · KOSIS ##": "@ · KOSIS ##",
    "@ · MAFF #": "@ · MAFF #",
    "@ · MAFF estadística de producción y envío de @ y frutales # (e-Stat), Oficina de Estadística población # FAOSTAT": "@ · MAFF production and shipment statistics for @ and fruit # (e-Stat), Statistics Bureau population # FAOSTAT",
    "@ · MAGA El Agro en Cifras # (superficie del mapa de cobertura y uso de la tierra #), INE estimaciones de población # FAOSTAT": "@ · MAGA El Agro en Cifras # (area from the land cover and land use map #), INE population estimates # FAOSTAT",
    "@ · MAGA · FAOSTAT": "@ · MAGA · FAOSTAT",
    "@ · MAPA #": "@ · MAPA #",
    "@ · MAPA superficies y producciones # (provisional), INE población # FAOSTAT": "@ · MAPA area and production # (provisional), INE population # FAOSTAT",
    "@ · MIDAGRI #": "@ · MIDAGRI #",
    "@ · MIDAGRI El Agro en Cifras (@. #), INEI población # FAOSTAT": "@ · MIDAGRI El Agro en Cifras (@. #), INEI population # FAOSTAT",
    "@ · ODEPA · INE": "@ · ODEPA · INE",
    "@ · ODEPA/INE superficie hortícola # y catastros frutícolas CIREN-ODEPA, INE cultivos anuales #/# Censo # FAOSTAT": "@ · ODEPA/INE vegetable area # and CIREN-ODEPA fruit cadastres, INE annual crops #/# Census # FAOSTAT",
    "@ · PSA #": "@ · PSA #",
    "@ · PSA OpenSTAT producción de cultivos # PSA Censo de Población # FAOSTAT": "@ · PSA OpenSTAT crop production # PSA Census of Population # FAOSTAT",
    "@ · SIAP #": "@ · SIAP #",
    "@ · Statistics Canada #": "@ · Statistics Canada #",
    "@ · Statistics Canada # (@, @, invernadero, @, población), FAOSTAT": "@ · Statistics Canada # (@, @, greenhouse, @, population), FAOSTAT",
    "@ · Stats NZ Agricultural Production Survey # y censo agropecuario # (superficie por región), Stats NZ población estimada # FAOSTAT": "@ · Stats NZ Agricultural Production Survey # and agricultural census # (area by region), Stats NZ population estimate # FAOSTAT",
    "@ · Stats NZ · FAOSTAT": "@ · Stats NZ · FAOSTAT",
    "@ · TÜİK #": "@ · TÜİK #",
    "@ · TÜİK producción vegetal # (MEDAS), TÜİK población ADNKS # FAOSTAT": "@ · TÜİK crop production # (MEDAS), TÜİK ADNKS population # FAOSTAT",
    "@ · USDA NASS #": "@ · USDA NASS #",
    "@ · USDA NASS # Censo Agropecuario # Census Bureau # FAOSTAT": "@ · USDA NASS # Census of Agriculture # Census Bureau # FAOSTAT",
    "@, @": "@, @",
    "@, @ y @, @, @, @, @, @, @, @, @": "@, @ and @, @, @, @, @, @, @, @, @",
    "@, @ y @, Centroamérica, Caribe": "@, @ and @, Central America, Caribbean",
    "@, @, @": "@, @, @",
    "@, @, @, @": "@, @, @, @",
    "@, @, @, @, @": "@, @, @, @, @",
    "@, @, @, @, @, @": "@, @, @, @, @, @",
    "@, @, @, @, @, @ rojo, @": "@, @, @, @, @, red @, @",
    "@, @, @, @, @, @, @": "@, @, @, @, @, @, @",
    "@, @, @, @, @, @, @, @": "@, @, @, @, @, @, @, @",
    "@, @, @, @, @, @, @, @, @": "@, @, @, @, @, @, @, @, @",
})

# ---------------------------------------------------------------------------
# Lote 2
# ---------------------------------------------------------------------------
T.update({
    "@, @, @, @, @, @, @, @, @, @": "@, @, @, @, @, @, @, @, @, @",
    "@, @, @, @, @, @, @, @, @, @, @": "@, @, @, @, @, @, @, @, @, @, @",
    "@, @, @, @, @, @, @, @, @, @, @, @": "@, @, @, @, @, @, @, @, @, @, @, @",
    "@, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @": "@, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @",
    "@, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @": "@, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @",
    "@, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, mora, @, @, @, @, @, @, @, @": "@, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, blackberry, @, @, @, @, @, @, @, @",
    "@, @, @, @, @, @, @, @, @, @, @, @, @, @, @, chabacano, @, @, @, @, @, @, @, @, @": "@, @, @, @, @, @, @, @, @, @, @, @, @, @, @, apricot, @, @, @, @, @, @, @, @, @",
    "@, @, @, @, @, @, @, @, @, @, @, @, @, mora, chabacano, @": "@, @, @, @, @, @, @, @, @, @, @, @, @, blackberry, apricot, @",
    "@, @, @, @, @, @, @, @, @, @, @, @, berries, @, @, @, @, @": "@, @, @, @, @, @, @, @, @, @, @, @, berries, @, @, @, @, @",
    "@, @, @, @, @, @, @, @, @, chabacano, @": "@, @, @, @, @, @, @, @, @, apricot, @",
    "@, @, @, @, @, @, @, @, @, chile": "@, @, @, @, @, @, @, @, @, chili",
    "@, @, @, @, @, @, @, @, berries, @, @, @, @, @, @": "@, @, @, @, @, @, @, @, berries, @, @, @, @, @, @",
    "@, @, @, @, @, berries, @, @, col, @, @, calabaza y zapallo, @, pimiento, @": "@, @, @, @, @, berries, @, @, cabbage, @, @, squash and pumpkin, @, bell pepper, @",
    "@, @, @, berries, @, @, @, @, @, @ y nabo, @": "@, @, @, berries, @, @, @, @, @, @ and turnip, @",
    "@, @, @, pimiento, @, @, @, @, @, @, @": "@, @, @, bell pepper, @, @, @, @, @, @, @",
    "@, @, berries": "@, @, berries",
    "@, @, berries, @, @, @, @, @, @, @, @, @, @, @, @": "@, @, berries, @, @, @, @, @, @, @, @, @, @, @, @",
    "@, Caribe": "@, Caribbean",
    "@, berries, @, @": "@, berries, @, @",
    "@, brocolini y @, como la partida de la FAO.": "@, broccolini and @, as in the FAO item.",
    "@, chile y pimiento, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, berries, chabacano, @, @": "@, chili and bell pepper, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, berries, apricot, @, @",
    "@, chile, @, @, @, @, @, @, @, @, @, @, @, berries": "@, chili, @, @, @, @, @, @, @, @, @, @, @, berries",
    "@, pimiento y guindilla, @, @, @, @, @, @, @, @, @, @, @, @, @, @, berries, @, @, @, @, @": "@, pepper and chili, @, @, @, @, @, @, @, @, @, @, @, @, @, @, berries, @, @, @, @, @",
    "@, pimiento, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, chabacano, @": "@, bell pepper, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, apricot, @",
    "@, pimiento, @, @, @, @, berries, @, @, @, @, @, @, @, @": "@, bell pepper, @, @, @, @, berries, @, @, @, @, @, @, @, @",
    "@: # mil t": "@: #k t",
    "@: # t": "@: # t",
    "@: #% de la producción anual": "@: #% of annual production",
    "@: $#/kg": "@: MX$#/kg",
    "@: lugar # de #": "@: rank # of #",
    "@: modifica supuestos y compara la ruta vía centrales de abasto contra una distribución directa región-región.": "@: change the assumptions and compare the route through wholesale markets against direct region-to-region distribution.",
    "@: producción publicada por provincia (Eurostat apro_cpshr, datos de Statbel). Demás productos: producción nacional de FAOSTAT # repartida entre provincias según la superficie del grupo de cultivos en la encuesta de estructura de las explotaciones # (bajo vidrio, aire libre, frutales de pepita, de hueso, berries); marcada como estimada. Población de Eurostat.": "@: production published by province (Eurostat apro_cpshr, Statbel data). Other products: FAOSTAT # national production allocated among provinces by crop-group area in the farm structure survey # (under glass, open field, pome fruit, stone fruit, berries); marked as estimated. Population from Eurostat.",
    "@; casi todo se exporta congelado.": "@; almost all of it is exported frozen.",
    "A dónde envía su excedente (modelo)": "Where it ships its surplus (model)",
    "A dónde exporta (valor)": "Where it exports (value)",
    "A dónde va la exportación latinoamericana (valor)": "Where Latin American exports go (value)",
    "A quién le compra @": "Who @ buys from",
    "A quién le vende @": "Who @ sells to",
    "ABS ##": "ABS ##",
    "Abastece a": "Supplies",
    "Abóbora: calabaza y @.": "Abóbora: squash and @.",
    "Acapulco": "Acapulco",
    "Agreste SAA #": "Agreste SAA #",
    "Agrio Sin Semilla": "Sour, Seedless",
    "Agrio con Semilla": "Sour, Seeded",
    "Agroalimentario": "Agri-Food",
    "Ahorro potencial:": "Potential savings:",
    "Ahuyama, calabacín y calabaza.": "Ahuyama, zucchini and squash.",
    "Ají y pimiento": "Chili and bell pepper",
    "Ají y pimiento en @": "Chili and bell pepper in @",
    "Ají, piquillo y pimiento en fresco (sin páprika seca).": "Ají, piquillo and fresh bell pepper (excludes dried paprika).",
    "Al aire libre y de invernadero.": "Open field and greenhouse.",
    "Al productor": "To the grower",
    "Alfa": "Alfa",
    "Alpha": "Alpha",
    "Amarilla": "Yellow",
    "Amarillo": "Yellow",
    "Aparente #: producción − exportación + importación (# kg)": "Apparent #: production − exports + imports (# kg)",
    "Aporte estimado a exportación": "Estimated contribution to exports",
    "Asia y Oceanía": "Asia and Oceania",
    "Ataulfo": "Ataulfo",
    "Autosuf.": "Self-suff.",
    "Autosuficiencia": "Self-sufficiency",
    "Autosuficiencia #% · importado #%": "Self-sufficiency #% · imported #%",
    "Autosuficiencia local": "Local self-sufficiency",
    "Autosuficiencia mundial": "Global self-sufficiency",
    "Autosuficiencia nacional. La producción alcanzaría para": "National self-sufficiency. Production would be enough for",
    "Autosuficiencia regional": "Regional self-sufficiency",
    "Autosuficiencia: @": "Self-sufficiency: @",
    "Autosuficiencia: @ (seco y verde)": "Self-sufficiency: @ (dried and green)",
    "Autosuficiencia: @ para industria": "Self-sufficiency: @ for processing",
    "Autosuficiencia: Ají y pimiento": "Self-sufficiency: Chili and bell pepper",
    "Autosuficiencia: Berries (@ y @)": "Self-sufficiency: Berries (@ and @)",
    "Autosuficiencia: Calabaza y @": "Self-sufficiency: Squash and @",
    "Autosuficiencia: Calabaza y zapallo": "Self-sufficiency: Squash and pumpkin",
    "Autosuficiente (#–#×)": "Self-sufficient (#–#×)",
    "Barras: toneladas embarcadas por mes según su procedencia (reporte semanal de embarques del USDA; la producción de @ que no pasa por los distritos reportados no aparece). Los meses resaltados tienen precio de mayoreo al menos #% arriba de la mediana del año.": "Bars: tonnes shipped per month by origin (USDA weekly shipment report; @ production that does not pass through the reported districts is not shown). Highlighted months have a wholesale price at least #% above the year's median.",
    "Bartlett": "Bartlett",
    "Base de consumo": "Consumption baseline",
    "Berries (@ y @)": "Berries (@ and @)",
    "Berries (@ y @) en @": "Berries (@ and @) in @",
    "Berries (@, @ y @)": "Berries (@, @ and @)",
    "Berries (@, @ y boysenberry)": "Berries (@, @ and boysenberry)",
    "Berries (@, @ y mora)": "Berries (@, @ and blackberry)",
    "Berries (@, @ y otros)": "Berries (@, @ and others)",
    "Berries (@, @, @ y grosella)": "Berries (@, @, @ and currant)",
    "Berries (grosella negra, @ y @)": "Berries (black currant, @ and @)",
    "Blanca": "White",
    "Blanca Sin Rabo": "White, Stemless",
    "Blanca con Cáscara": "White, Unpeeled",
    "Bola": "Round",
    "CBS #": "CBS #",
    "CEDA Iztapalapa (CDMX)": "CEDA Iztapalapa (CDMX)",
    "CONAPO – Proyecciones de población": "CONAPO – Population projections",
    "Cadena de precio: productor → central de abasto": "Price chain: grower → wholesale market",
    "Cadena de precio: productor → consumidor": "Price chain: grower → consumer",
    "Caen más": "Biggest decliners",
    "Calabacín (zucchini), calabaza y zapallo.": "Zucchini, squash and pumpkin.",
    "Calabacín y calabaza.": "Zucchini and squash.",
    "Calabaza (kabocha).": "Squash (kabocha).",
    "Calabaza y @": "Squash and @",
    "Calabaza y @ (zucchini).": "Squash and @ (zucchini).",
    "Calabaza y @ en @": "Squash and @ in @",
    "Calabaza y calabacín.": "Squash and zucchini.",
    "Calabaza y zapallo": "Squash and pumpkin",
    "Calabaza y zapallo en @": "Squash and pumpkin in @",
    "Calabaza, @ y zucchini.": "Squash, @ and zucchini.",
    "Calamansi (@ filipino)": "Calamansi (Philippine @)",
    "Calendario comercial en @": "Trade calendar in @",
    "Calexico y San Luis": "Calexico and San Luis",
    "Calexico y San Luis · # mil t": "Calexico and San Luis · #k t",
    "Cambio en producción entre los # mayores productores (promedio de los # primeros años contra los # últimos).": "Change in production among the # largest producers (average of the first # years vs. the last #).",
    "Cantaloupe ##": "Cantaloupe ##",
    "Cantaloupe s/clasif.": "Cantaloupe, ungraded",
    "Cargando # municipios…": "Loading # municipalities…",
    "Cd. Juárez": "Cd. Juárez",
    "Cd. Obregón": "Cd. Obregón",
    "Censo Agropecuario Nacional # del INE: producción en toneladas métricas por departamento publicada por el INE (año agrícola ## cifras preliminares). @ no tiene producción censada. Banano y @: producción de FAOSTAT # repartida según el censo (estimado), porque el censo no capta la mayor parte del banano de exportación. Población: proyecciones del INE para # (base Censo #).": "INE National Agricultural Census #: production in metric tons by department published by INE (## crop year, preliminary figures). @ has no census production. Banana and @: FAOSTAT # production allocated by the census (estimated), because the census does not capture most export bananas. Population: INE projections for # (Census # base).",
    "Central de Abasto": "Wholesale Market",
    "Centrales": "Wholesale markets",
    "Centrales de otros estados que surte (observado)": "Wholesale markets in other states it supplies (observed)",
    "Centrales más baratas y más caras": "Cheapest and most expensive wholesale markets",
    "Centroamérica": "Central America",
    "Centroamérica, @": "Central America, @",
    "Chetumal": "Chetumal",
    "Chino": "Chinese",
    "Cobertura": "Coverage",
    "Cobertura de la demanda con la cosecha de cada mes": "Demand coverage by each month's harvest",
    "Col (repollo)": "Cabbage",
    "Col china y repollo": "Chinese cabbage and cabbage",
    "Comercio ESTIMADO: la fracción # agrupa @, @ y moras; su volumen y valor se reparten entre @ y @ en proporción a la producción SIAP # (mismos destinos). PROFECO no la registra (precio al consumidor de respaldo aproximado).": "ESTIMATED trade: tariff line # groups @, @ and blackberries; its volume and value are split between @ and @ in proportion to SIAP # production (same destinations). PROFECO does not track it (approximate fallback consumer price).",
    "Comercio ESTIMADO: la fracción # agrupa @, @ y moras; su volumen y valor se reparten entre @ y @ en proporción a la producción SIAP # (mismos destinos). SNIIM y PROFECO no la cotizan (precios de respaldo aproximados).": "ESTIMATED trade: tariff line # groups @, @ and blackberries; its volume and value are split between @ and @ in proportion to SIAP # production (same destinations). SNIIM and PROFECO do not quote it (approximate fallback prices).",
    "Comercio exterior de @ (INEGI/SE), vía": "Foreign trade of @ (INEGI/SE), via",
    "Comercio preliminar": "Preliminary trade",
    "Comercio: Comtrade/INEGI #": "Trade: Comtrade/INEGI #",
    "Comercio: fracciones # y # (@ repollada y demás lechugas). PROFECO la registra por pieza, por lo que no hay precio al consumidor por kg; el valor de respaldo es aproximado.": "Trade: tariff lines # and # (head @ and other lettuces). PROFECO records it per piece, so there is no consumer price per kg; the fallback value is approximate.",
    "Comercio: fracción # (@ en fresco). El @ congelado (#) no está incluido.": "Trade: tariff line # (fresh @). Frozen @ (#) is not included.",
    "Comercio: fracción # (arándanos y demás Vaccinium). SNIIM y PROFECO no lo cotizan: sin precio de mayoreo ni al consumidor oficial; los valores de respaldo son aproximados.": "Trade: tariff line # (blueberries and other Vaccinium). SNIIM and PROFECO do not quote it: no official wholesale or consumer price; fallback values are approximate.",
    "Comercio: fracción # (calabazas en fresco, incluye calabaza madura y @). La exportación oficial supera la producción SIAP de @, por lo que el balance usa el consumo per cápita del Panorama.": "Trade: tariff line # (fresh squash, including mature squash and @). Official exports exceed SIAP production of @, so the balance uses the Panorama per capita consumption.",
    "Comercio: fracción # (duraznos, incluidos griñones y nectarinas).": "Trade: tariff line # (peaches, including nectarines).",
    "Comercio: fracción # (melones distintos de la @).": "Trade: tariff line # (melons other than @).",
    "Comercio: fracción # (pepinos y pepinillos).": "Trade: tariff line # (cucumbers and gherkins).",
    "Comercio: fracción # (toronjas y pomelos).": "Trade: tariff line # (grapefruit and pomelos).",
    "Comercio: fracción # La exportación oficial # supera la producción SIAP, por lo que el balance usa el consumo per cápita del Panorama. PROFECO no la registra (precio al consumidor de respaldo aproximado).": "Trade: tariff line # Official exports # exceed SIAP production, so the balance uses the Panorama per capita consumption. PROFECO does not track it (approximate fallback consumer price).",
    "Comercio: fracción # PROFECO no lo registra (precio al consumidor de respaldo aproximado).": "Trade: tariff line # PROFECO does not track it (approximate fallback consumer price).",
    "Competencia en @": "Competition in @",
    "Compra fuera de @": "Purchases outside @",
    "Comtrade #": "Comtrade #",
    "Comunidad autónoma": "Autonomous community",
    "Comunidad autónoma líder": "Leading autonomous community",
    "Comunidad autónomas grandes que no cubren ni la mitad de su demanda:": "Large autonomous communities that do not cover even half of their demand:",
    "Comunidad autónomas que más importan (estimado)": "Autonomous communities that import the most (estimated)",
    "Con": "With",
    "Con ruta directa región → región, #% menos intermediación mayorista y #% menos margen minorista,\n          el precio al consumidor pasaría de": "With a direct region → region route, #% less wholesale intermediation and #% less retail margin,\n          the consumer price would go from",
    "Con ruta directa región → región, #% menos intermediación mayorista,\n          el precio de mayoreo pasaría de": "With a direct region → region route and #% less wholesale intermediation,\n          the wholesale price would go from",
    "Consumidor (PROFECO)": "Consumer (PROFECO)",
    "Consumidor (PROFECO) · #% de la mediana nacional": "Consumer (PROFECO) · #% of the national median",
    "Consumo aparente por persona": "Apparent consumption per person",
    "Consumo aparente por persona: @": "Apparent consumption per person: @",
    "Consumo aparente · # kg por persona": "Apparent consumption · # kg per person",
    "Consumo nacional estimado": "Estimated national consumption",
    "Consumo oficial vs. disponibilidad #:": "Official consumption vs. # availability:",
    "Consumo per cápita (kg/año)": "Per capita consumption (kg/year)",
    "Consumo: Panorama SIAP #": "Consumption: Panorama SIAP #",
    "Cosecha": "Harvest",
    "Cosecha #": "Harvest #",
    "Cosecha # por prefectura del MAFF. El MAFF solo encuesta las prefecturas productoras principales de cada cultivo: el resto del total nacional se reparte entre las demás según su población (estimado).": "# harvest by prefecture from MAFF. MAFF only surveys the main producing prefectures for each crop: the rest of the national total is allocated among the others by population (estimated).",
    "Cosecha oficial por voivodato del GUS (año más reciente, #), sin estimaciones propias. Solo @ y @: el GUS no publica las @ por especie y voivodato.": "Official harvest by voivodeship from GUS (most recent year, #), with no in-house estimates. Only @ and @: GUS does not publish @ by species and voivodeship.",
    "Costos logísticos": "Logistics costs",
    "Crecen más": "Biggest gainers",
    "Criolla": "Native",
    "Cruce con @ (precio FOB)": "Border crossing with @ (FOB price)",
    "Cuautla": "Cuautla",
    "Culiacán": "Culiacán",
    "Culiacán:": "Culiacán:",
    "Cuándo cruza (t por mes)": "When it crosses (t per month)",
    "Cuándo entra cada competidor": "When each competitor enters the market",
    "Cuánto produce cada comunidad autónoma, si cubre su demanda y cuánto de lo que consume se importa. Haz clic en una comunidad autónoma para ver su portafolio.": "How much each autonomous community produces, whether it covers its demand and how much of what it consumes is imported. Click an autonomous community to see its portfolio.",
    "Cuánto produce cada departamento, si cubre su demanda y cuánto de lo que consume se importa. Haz clic en un departamento para ver su portafolio.": "How much each department produces, whether it covers its demand and how much of what it consumes is imported. Click a department to see its portfolio.",
    "Cuánto produce cada estado, si cubre su demanda y cuánto de lo que consume se importa. Haz clic en un estado para ver su portafolio.": "How much each state produces, whether it covers its demand and how much of what it consumes is imported. Click a state to see its portfolio.",
    "Cuánto produce cada prefectura, si cubre su demanda y cuánto de lo que consume se importa. Haz clic en una prefectura para ver su portafolio.": "How much each prefecture produces, whether it covers its demand and how much of what it consumes is imported. Click a prefecture to see its portfolio.",
    "Cuánto produce cada provincia, si cubre su demanda y cuánto de lo que consume se importa. Haz clic en una provincia para ver su portafolio.": "How much each province produces, whether it covers its demand and how much of what it consumes is imported. Click a province to see its portfolio.",
    "Cuánto produce cada región, si cubre su demanda y cuánto de lo que consume se importa. Haz clic en una región para ver su portafolio.": "How much each region produces, whether it covers its demand and how much of what it consumes is imported. Click a region to see its portfolio.",
    "Cuánto produce cada voivodato, si cubre su demanda y cuánto de lo que consume se importa. Haz clic en un voivodato para ver su portafolio.": "How much each voivodeship produces, whether it covers its demand and how much of what it consumes is imported. Click a voivodeship to see its portfolio.",
    "Cáscara de papel": "Paper-shell",
    "Cómo leer este mapa": "How to read this map",
    "De @": "From @",
    "De cada $# que paga el consumidor, el productor recibe": "Of every $# the consumer pays, the grower receives",
    "De dónde importa (volumen)": "Where it imports from (volume)",
    "De dónde viene lo que se vende": "Where what is sold comes from",
    "De lo que exporta la región en estas @ y @,": "Of what the region exports in these @ and @,",
    "Del campo a la mesa · # países": "From farm to table · # countries",
    "Demanda": "Demand",
    "Demanda por comunidad autónoma = población # × consumo aparente nacional (producción + importación − exportación).": "Demand by autonomous community = # population × national apparent consumption (production + imports − exports).",
    "Demanda por departamento = población # × consumo aparente nacional (producción + importación − exportación).": "Demand by department = # population × national apparent consumption (production + imports − exports).",
    "Demanda por estado = población # × consumo aparente nacional (producción + importación − exportación).": "Demand by state = # population × national apparent consumption (production + imports − exports).",
    "Demanda por prefectura = población # × consumo aparente nacional (producción + importación − exportación).": "Demand by prefecture = # population × national apparent consumption (production + imports − exports).",
    "Demanda por provincia = población # × consumo aparente nacional (producción + importación − exportación).": "Demand by province = # population × national apparent consumption (production + imports − exports).",
    "Demanda por región = población # × consumo aparente nacional (producción + importación − exportación).": "Demand by region = # population × national apparent consumption (production + imports − exports).",
    "Demanda por voivodato = población # × consumo aparente nacional (producción + importación − exportación).": "Demand by voivodeship = # population × national apparent consumption (production + imports − exports).",
    "Demanda propia": "Own demand",
    "Departamento": "Department",
    "Departamento líder": "Leading department",
    "Departamentos grandes que no cubren ni la mitad de su demanda:": "Large departments that do not cover even half of their demand:",
    "Departamentos que más importan (estimado)": "Departments that import the most (estimated)",
    "Depende de importaciones en": "Depends on imports for",
    "Dependencia de importaciones": "Import dependence",
    "Dependencia de importaciones (estimada): @": "Import dependence (estimated): @",
    "Dependencia de importaciones (estimada): @ (seco y verde)": "Import dependence (estimated): @ (dried and green)",
    "Destino de las exportaciones (por volumen)": "Export destinations (by volume)",
    "Diferencia entre lo que recibe el productor y el precio en central de abasto. El transporte modelado explica\n          ≈ $#/kg; el resto,": "Difference between what the grower receives and the wholesale market price. Modeled transport explains\n          ≈ MX$#/kg; the rest,",
    "Directa región → región": "Direct region → region",
    "Disponibilidad aparente = producción − exportación + importación; incluye mermas y usos industriales. Países con menos de # millón de habitantes no se listan como deficitarios.": "Apparent availability = production − exports + imports; includes losses and industrial uses. Countries with fewer than # million inhabitants are not listed as deficit countries.",
    "Disponible por persona (mundial)": "Available per person (world)",
    "Disponible por persona (regional)": "Available per person (regional)",
    "Distancia media": "Average distance",
    "D´anjou": "D´anjou",
    "Dónde puede vender @": "Where @ can sell",
    "ELSTAT #": "ELSTAT #",
    "ENIGH (INEGI)": "ENIGH (INEGI)",
    "EVA #": "EVA #",
    "Ecatepec": "Ecatepec",
    "El Panorama Agroalimentario # no incluye ficha de @: el consumo per cápita es de respaldo (consumo aparente # = producción − exportación + importación). Comercio: fracción # (zanahorias y nabos).": "The Panorama Agroalimentario # has no sheet for @: per capita consumption is a fallback (apparent consumption # = production − exports + imports). Trade: tariff line # (carrots and turnips).",
    "El SIAP reporta el @ dentro de '@ verde' y el archivo municipal no separa variedades. En comercio, la fracción # incluye chiles y pimientos.": "SIAP reports @ within 'green @' and the municipal file does not separate varieties. In trade, tariff line # includes chilies and peppers.",
    "El color de cada estado dice si su producción alcanza para su población (@: le falta; verde: le sobra). Activa": "Each state's color shows whether its production is enough for its population (@: shortfall; green: surplus). Turn on",
    "El comercio de la FAO agrupa @; aquí se asigna todo a @.": "FAO trade groups @; here it is all assigned to @.",
    "El consumo oficial (# kg, datos #) coincide con la\n      disponibilidad aparente # (# kg): balance consistente.": "Official consumption (# kg, # data) matches\n      apparent availability # (# kg): consistent balance.",
    "Elige un producto": "Choose a product",
    "Elige un producto en la lista o en la tabla para ver su mapa, su cadena de precio y sus escenarios.": "Choose a product from the list or the table to see its map, price chain and scenarios.",
    "Elige un producto para ver quién produce, quién exporta y quién depende de importaciones. Haz clic en un país para ver su portafolio.": "Choose a product to see who produces, who exports and who depends on imports. Click a country to see its portfolio.",
    "Embarques semanales que el USDA registra en los cruces con @ (reporte National Shipping Point Trends, # cwt = # t). No cubre todos los pasos: suele sumar entre #% y #% de lo que @ reporta exportar a @": "Weekly shipments recorded by USDA at border crossings with @ (National Shipping Point Trends report, # cwt = # t). It does not cover all ports of entry: it usually adds up to between #% and #% of what @ reports exporting to @",
    "Empezar": "Start",
    "En @ la FAO reporta # Mt en #; el SIAP registra # Mt en # Para comparar países se usa FAOSTAT en todos.": "For @, FAO reports # Mt in #; SIAP records # Mt in # FAOSTAT is used for all countries so they can be compared.",
    "En @ la FAO reporta # mil t en #; el SIAP registra # mil t en # Para comparar países se usa FAOSTAT en todos.": "For @, FAO reports #k t in #; SIAP records #k t in # FAOSTAT is used for all countries so they can be compared.",
    "En el año, la disponibilidad nacional cubre solo": "Over the year, national availability covers only",
    "Entidad": "State",
    "Envía a otras entidades": "Ships to other states",
    "Es autosuficiente en": "Self-sufficient in",
    "Escenario": "Scenario",
    "Escenario: escalonar la cosecha (siembras escalonadas, invernadero, almacenamiento)": "Scenario: stagger the harvest (staggered planting, greenhouse, storage)",
    "Escenario: variación de producción en SIN": "Scenario: production change in SIN",
    "Esri, HERE, Garmin, © OpenStreetMap": "Esri, HERE, Garmin, © OpenStreetMap",
    "Estacionalidad": "Seasonality",
    "Estacionalidad: cosecha vs. precio": "Seasonality: harvest vs. price",
    "Estado": "State",
    "Estado de los datos:": "Data status:",
    "Estado líder": "Leading state",
    "Estados": "States",
    "Estados grandes que no cubren ni la mitad de su demanda:": "Large states that do not cover even half of their demand:",
    "Estados más baratos y más caros para el consumidor": "Cheapest and most expensive states for consumers",
    "Estados que más importan (estimado)": "States that import the most (estimated)",
    "Estimación: la importación se reparte entre comunidades autónomas según su déficit (demanda − producción propia).": "Estimate: imports are allocated among autonomous communities by their deficit (demand − own production).",
    "Estimación: la importación se reparte entre departamentos según su déficit (demanda − producción propia).": "Estimate: imports are allocated among departments by their deficit (demand − own production).",
    "Estimación: la importación se reparte entre estados según su déficit (demanda − producción propia).": "Estimate: imports are allocated among states by their deficit (demand − own production).",
    "Estimación: la importación se reparte entre estados y territorios según su déficit (demanda − producción propia).": "Estimate: imports are allocated among states and territories by their deficit (demand − own production).",
    "Estimación: la importación se reparte entre prefecturas según su déficit (demanda − producción propia).": "Estimate: imports are allocated among prefectures by their deficit (demand − own production).",
    "Estimación: la importación se reparte entre provincias según su déficit (demanda − producción propia).": "Estimate: imports are allocated among provinces by their deficit (demand − own production).",
    "Estimación: la importación se reparte entre provincias y territorios según su déficit (demanda − producción propia).": "Estimate: imports are allocated among provinces and territories by their deficit (demand − own production).",
    "Estimación: la importación se reparte entre regiones según su déficit (demanda − producción propia).": "Estimate: imports are allocated among regions by their deficit (demand − own production).",
    "Estimación: la importación se reparte entre voivodatos según su déficit (demanda − producción propia).": "Estimate: imports are allocated among voivodeships by their deficit (demand − own production).",
    "Europa": "Europe",
    "Eurostat / FAOSTAT #": "Eurostat / FAOSTAT #",
    "Evaluaciones Agropecuarias Municipales (EVA): producción oficial por municipio sumada por departamento, sin estimaciones propias. Población: proyecciones DANE (Censo #) publicadas en TerriData.": "Municipal Agricultural Evaluations (EVA): official production by municipality summed by department, with no in-house estimates. Population: DANE projections (Census #) published in TerriData.",
    "Excedentario (#–#×)": "Surplus (#–#×)",
    "Exporta US$": "Exports US$",
    "Exporta en estas # @ y @": "Exports in these # @ and @",
    "Exportaciones (variación)": "Exports (change)",
    "Exportación": "Exports",
    "Exportación # Mt": "Exports # Mt",
    "Exportación # mil t": "Exports #k t",
    "Exportación # t": "Exports # t",
    "Exportación (preliminar)": "Exports (preliminary)",
    "Exportación a @: por dónde y cuándo cruza": "Exports to @: where and when it crosses",
    "Exportación mundial (# Mt)": "World exports (# Mt)",
    "Exportación mundial (# mil t)": "World exports (#k t)",
    "Exportación oficial · US$# M": "Official exports · US$#M",
    "Exportación oficial · US$# mil": "Official exports · US$#k",
    "Exportación oficial · US$# mil M": "Official exports · US$#B",
    "Exportación regional (# Mt)": "Regional exports (# Mt)",
    "Exportación regional (# mil t)": "Regional exports (#k t)",
    "Exportación · < US$# M": "Exports · < US$#M",
    "Exportación · US$# M": "Exports · US$#M",
    "Exportación · US$# mil M": "Exports · US$#B",
    "Exportación · —": "Exports · —",
    "FAOSTAT #": "FAOSTAT #",
    "FAOSTAT # (sin dato oficial por estado)": "FAOSTAT # (no official data by state)",
    "FAOSTAT # (sin dato oficial por provincia)": "FAOSTAT # (no official data by province)",
    "FAOSTAT # · # países de América Latina y el Caribe": "FAOSTAT # · # Latin American and Caribbean countries",
    "FAOSTAT # · # países del mundo": "FAOSTAT # · # countries worldwide",
    "FAOSTAT #–#": "FAOSTAT #–#",
})

# ---------------------------------------------------------------------------
# Lote 3
# ---------------------------------------------------------------------------
T.update({
    "FAOSTAT (FAO)": "FAOSTAT (FAO)",
    "FAOSTAT registra la @ de @ en la partida de @ verde (#); comercio de la partida de @ seca.": "FAOSTAT records @ from @ under the green @ item (#); trade from the dried @ item.",
    "Flete (MXN por tonelada-km)": "Freight (MXN per tonne-km)",
    "Flete total": "Total freight",
    "Flujos": "Flows",
    "Flujos internos": "Internal flows",
    "Fracciones arancelarias (SA): #": "Tariff lines (HS): #",
    "Fracciones arancelarias (SA): # #": "Tariff lines (HS): # #",
    "Fracciones arancelarias (SA): # # #": "Tariff lines (HS): # # #",
    "Frontera (FOB)": "Border (FOB)",
    "Fuentes": "Sources",
    "Fuentes oficiales # · SIAP · INEGI · SNIIM · PROFECO · CONAPO": "Official sources # · SIAP · INEGI · SNIIM · PROFECO · CONAPO",
    "Fuentes oficiales integradas": "Integrated official sources",
    "Fuentes y metodología": "Sources and methodology",
    "GUS": "GUS",
    "Gala": "Gala",
    "Galeana": "Galeana",
    "Globo": "Globe",
    "Golden": "Golden",
    "Golden Delicious": "Golden Delicious",
    "Gran abastecedor (>#×)": "Major supplier (>#×)",
    "Gran exportador (>#×)": "Major exporter (>#×)",
    "Grande": "Large",
    "Granel": "Bulk",
    "Granny Smith": "Granny Smith",
    "Guadalajara (Abasto)": "Guadalajara (Abasto)",
    "Guadalajara (Felipe Ángeles)": "Guadalajara (Felipe Ángeles)",
    "Guinda (wiśnie) y @ dulce (czereśnie). Comercio de FAOSTAT (partida de cerezas).": "Sour cherry (wiśnie) and sweet @ (czereśnie). FAOSTAT trade (cherries item).",
    "Guía rápida": "Quick guide",
    "Gómez Palacio": "Gómez Palacio",
    "Haz clic en un departamento del mapa o de la tabla de productores para ver su portafolio.": "Click a department on the map or in the producers table to see its portfolio.",
    "Haz clic en un estado del mapa o de la tabla de productores para ver su portafolio.": "Click a state on the map or in the producers table to see its portfolio.",
    "Haz clic en un estado o municipio": "Click a state or municipality",
    "Haz clic en un país del mapa o de la tabla de productores para ver su portafolio.": "Click a country on the map or in the producers table to see its portfolio.",
    "Haz clic en un voivodato del mapa o de la tabla de productores para ver su portafolio.": "Click a voivodeship on the map or in the producers table to see its portfolio.",
    "Haz clic en una comunidad autónoma del mapa o de la tabla de productores para ver su portafolio.": "Click an autonomous community on the map or in the producers table to see its portfolio.",
    "Haz clic en una prefectura del mapa o de la tabla de productores para ver su portafolio.": "Click a prefecture on the map or in the producers table to see its portfolio.",
    "Haz clic en una provincia del mapa o de la tabla de productores para ver su portafolio.": "Click a province on the map or in the producers table to see its portfolio.",
    "Haz clic en una región del mapa o de la tabla de productores para ver su portafolio.": "Click a region on the map or in the producers table to see its portfolio.",
    "Hermosillo": "Hermosillo",
    "Hoy (observado)": "Today (observed)",
    "Hoy le vende": "Currently sells",
    "IBGE PAM #": "IBGE PAM #",
    "INE @ #": "INE @ #",
    "INE · CAN #": "INE · CAN #",
    "INEC ESPAC #": "INEC ESPAC #",
    "INEC · ENA #": "INEC · ENA #",
    "INEGI – Censo #": "INEGI – Census #",
    "ISTAT #": "ISTAT #",
    "Importaciones": "Imports",
    "Importaciones de @ por país de origen y mes, según @ (UN Comtrade), producto fresco.": "Imports of @ by country of origin and month, as reported by @ (UN Comtrade), fresh product.",
    "Importación": "Imports",
    "Importación # Mt": "Imports # Mt",
    "Importación # mil t": "Imports #k t",
    "Importación # t": "Imports # t",
    "Importación (preliminar)": "Imports (preliminary)",
    "Importación oficial": "Official imports",
    "Importación oficial · US$# M": "Official imports · US$#M",
    "Importación oficial · US$# mil": "Official imports · US$#k",
    "Importación · < US$# M": "Imports · < US$#M",
    "Importación · US$# M": "Imports · US$#M",
    "Importación · US$# mil M": "Imports · US$#B",
    "Importación · —": "Imports · —",
    "Importación: solo @ fresca y para siembra (#). Las papas congeladas/procesadas (#) no están incluidas y son un volumen importante.": "Imports: only fresh and seed @ (#). Frozen/processed potatoes (#) are not included and are a significant volume.",
    "Importado": "Imported",
    "Importado en estas @ y @ (estimado)": "Imported in these @ and @ (estimated)",
    "Incluye @.": "Includes @.",
    "Intermediación $#": "Intermediation $#",
    "Italiana": "Italian",
    "Jalapeño": "Jalapeño",
    "KOSIS ##": "KOSIS ##",
    "Kent": "Kent",
    "La cosecha cubre la demanda todos los meses.\n        \n        Supone exportación proporcional a la cosecha e importación pareja en el año.": "The harvest covers demand every month.\n        \n        Assumes exports proportional to the harvest and imports spread evenly over the year.",
    "La fracción arancelaria # agrupa @, @ y mangostán; el @ representa la gran mayoría.": "Tariff line # groups @, @ and mangosteen; @ accounts for the vast majority.",
    "La partida de la FAO agrupa @. Reparto según la superficie de @ en conjunto (arveja, @, @, chile pimiento, ejote, @, @, repollo y @) de cada departamento en el mapa de uso de la tierra # del MAGA.": "The FAO item groups @. Allocated by each department's combined @ area (peas, @, @, bell pepper, green beans, @, @, cabbage and @) in MAGA's land use map #.",
    "Las cifras de FAOSTAT para @ pueden diferir de las del SIAP por revisiones y definiciones; en la vista @ se usan las del SIAP.": "FAOSTAT figures for @ may differ from SIAP's due to revisions and definitions; the @ view uses SIAP figures.",
    "Leaflet": "Leaflet",
    "Lee el mapa.": "Read the map.",
    "León": "León",
    "Lo que cruza de @": "What crosses from @",
    "Lo que muestran los datos": "What the data show",
    "Logística (# Mt movidas entre entidades e importación)": "Logistics (# Mt moved between states and imports)",
    "Logística (# mil t movidas entre entidades e importación)": "Logistics (#k t moved between states and imports)",
    "Lugar": "Rank",
    "Líder": "Leader",
    "Líder mundial en @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @": "World leader in @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @, @",
    "Líder nacional en @": "National leader in @",
    "Líder nacional en @, @ (witlof), @, berries (@, @, @ y grosella), @": "National leader in @, @ (witlof), @, berries (@, @, @ and currant), @",
    "Líder nacional en @, @, @": "National leader in @, @, @",
    "Líder nacional en @, @, @ y nabo, @, @ y achicoria (endibia), @, @, @": "National leader in @, @, @ and turnip, @, @ and chicory (endive), @, @, @",
    "Líder nacional en @, @, @, @": "National leader in @, @, @, @",
    "Líder nacional en @, @, @, @, @": "National leader in @, @, @, @, @",
    "Líder nacional en @, @, @, @, @, @": "National leader in @, @, @, @, @, @",
    "Líder nacional en @, @, @, @, @, @, @": "National leader in @, @, @, @, @, @, @",
    "Líder nacional en @, @, @, @, @, @, @, @": "National leader in @, @, @, @, @, @, @, @",
    "Líder nacional en @, @, @, @, @, @, @, @, @, @, @, @": "National leader in @, @, @, @, @, @, @, @, @, @, @, @",
    "Líder nacional en @, @, @, @, @, @, @, @, @, @, @, @, @": "National leader in @, @, @, @, @, @, @, @, @, @, @, @, @",
    "Líder nacional en @, @, chile (seco y verde)": "National leader in @, @, chili (dried and green)",
    "Líder nacional en @, pimiento y guindilla, @, @, @, @, @, @, @, @, @, @, @": "National leader in @, pepper and chili, @, @, @, @, @, @, @, @, @, @, @",
    "Líder regional en @, @, @, @, @, @, @, @, @, @, @, @, @, @": "Regional leader in @, @, @, @, @, @, @, @, @, @, @, @, @, @",
    "MAFF #": "MAFF #",
    "MAGA · FAOSTAT": "MAGA · FAOSTAT",
    "MAPA #": "MAPA #",
    "MIDAGRI #": "MIDAGRI #",
    "Manila": "Manila",
    "Mapa": "Map",
    "Margen minorista (consumidor − mayoreo): $#/kg · # registros de precio en tiendas y mercados.": "Retail margin (consumer − wholesale): MX$#/kg · # price records from stores and markets.",
    "Mayor cosecha en": "Largest harvest in",
    "Mayoreo (SNIIM)": "Wholesale (SNIIM)",
    "Mayoreo en sus centrales (SNIIM)": "Wholesale at its markets (SNIIM)",
    "Mayoreo en sus centrales (SNIIM) · margen minorista $#": "Wholesale at its markets (SNIIM) · retail margin $#",
    "Mayoreo, origen @": "Wholesale, origin @",
    "Mazatlán": "Mazatlán",
    "Mazatlán:": "Mazatlán:",
    "McAllen · # mil t": "McAllen · #k t",
    "McAllen · US$# · # mil t": "McAllen · US$# · #k t",
    "McAllen, @": "McAllen, @",
    "Mediana": "Median",
    "Mediana en # mercados terminales": "Median across # terminal markets",
    "Medio Oriente y África": "Middle East and Africa",
    "Mejores meses para vender:": "Best months to sell:",
    "Melocotón": "Peach",
    "Mercados": "Markets",
    "Mercados terminales (USDA)": "Terminal markets (USDA)",
    "Merma": "Shrink",
    "Merma por cada # km (%)": "Shrink per # km (%)",
    "Meses en que la cosecha nacional no alcanza a cubrir la demanda:": "Months when the national harvest does not cover demand:",
    "Metodología": "Methodology",
    "Mexicano (con semilla)": "Mexican (seeded)",
    "Minorista $#": "Retail $#",
    "Modelo simplificado: asignación de costo mínimo por distancia (no considera estacionalidad,\n      capacidad de carreteras, cadena de frío ni contratos existentes). Sirve para comparar escenarios, no como pronóstico.": "Simplified model: least-cost allocation by distance (does not account for seasonality,\n      road capacity, cold chain or existing contracts). Useful for comparing scenarios, not as a forecast.",
    "Monterrey (Estrella)": "Monterrey (Estrella)",
    "Mora (@)": "Blackberry (@)",
    "Morada": "Purple",
    "Morelia": "Morelia",
    "Morrón Verde": "Green Bell",
    "Municipio": "Municipality",
    "Municipios": "Municipalities",
    "Mérida": "Mérida",
    "Mérida (Casa del Pueblo)": "Mérida (Casa del Pueblo)",
    "N Carolina-S Carolina": "N Carolina-S Carolina",
    "NASS no separa @ fresca de la de proceso: la producción incluye @ para industria.": "NASS does not separate fresh @ from processing: production includes @ for processing.",
    "No cubren su consumo aparente:": "Not covering their apparent consumption:",
    "No importa": "Does not import",
    "No se autoabastece ·": "Not self-sufficient ·",
    "Nogales · # mil t": "Nogales · #k t",
    "Nogales · # t": "Nogales · # t",
    "Nogales · US$# · # mil t": "Nogales · US$# · #k t",
    "Nogales, @": "Nogales, @",
    "Nopalitos (@ verdura; excluye @ forrajero). Sin fracción arancelaria propia (va dentro de # 'las demás @'): sin comercio exterior oficial.": "Nopalitos (vegetable @; excludes forage @). No tariff line of its own (it falls under # 'other @'): no official foreign trade.",
    "Nuevo Laredo (aduana)": "Nuevo Laredo (customs)",
    "ODEPA · INE": "ODEPA · INE",
    "Oferta y demanda": "Supply and demand",
    "Oficial: Panorama SIAP # (# kg, datos #)": "Official: Panorama SIAP # (# kg, # data)",
    "Ojo: @, @ y otros centros logísticos compran para reexportar a toda Europa. Es un punto de partida: no considera aranceles, requisitos fitosanitarios ni acceso sanitario para producto mexicano. Elige": "Note: @, @ and other logistics hubs buy to re-export across Europe. This is a starting point: it does not account for tariffs, phytosanitary requirements or sanitary market access for Mexican product. Choose",
    "Oportunidad para @": "Opportunity for @",
    "Oportunidad para @: @": "Opportunity for @: @",
    "Orejona grande": "Large Orejona",
    "Origen": "Origin",
    "Origen de las importaciones": "Origin of imports",
    "Otay Mesa · # mil t": "Otay Mesa · #k t",
    "Otay Mesa · US$# · # mil t": "Otay Mesa · US$# · #k t",
    "Otay Mesa, @": "Otay Mesa, @",
    "Otros": "Other",
    "Otros líderes:": "Other leaders:",
    "Otros: # mil t": "Other: #k t",
    "Otros: # t": "Other: # t",
    "Oxkutzcab": "Oxkutzcab",
    "PROFECO –": "PROFECO –",
    "PSA #": "PSA #",
    "Pachuca": "Pachuca",
    "Panorama Agroalimentario #": "Panorama Agroalimentario #",
    "Panorama nacional #": "National overview #",
    "Panorama · SNIIM · PROFECO": "Panorama · SNIIM · PROFECO",
    "Paquete": "Package",
    "Paraiso": "Paraiso",
    "Paraiso Petacón": "Paraiso Petacón",
    "País": "Country",
    "Países que más importan y cuánto de eso": "Countries that import the most and how much of that they do",
    "Persa (sin semilla)": "Persian (seedless)",
    "Pimiento": "Bell pepper",
    "Pimiento (invernadero)": "Bell pepper (greenhouse)",
    "Pimiento morrón": "Bell pepper",
    "Pimiento morrón (pimentão)": "Bell pepper (pimentão)",
    "Pimiento y guindilla": "Pepper and chili",
    "Población #": "Population #",
    "Población # (#)": "Population # (#)",
    "Población # (CONAPO #) · @": "Population # (CONAPO #) · @",
    "Población # (CONAPO #) · @ · producción estimada (entidad no desglosada)": "Population # (CONAPO #) · @ · estimated production (state not broken out)",
    "Población # M (#)": "Population #M (#)",
    "Población # M (FAOSTAT #)": "Population #M (FAOSTAT #)",
    "Poblano": "Poblano",
    "Por dónde cruza": "Where it crosses",
    "Por variedad": "By variety",
    "Portafolio de @": "@ portfolio",
    "Portafolio de @: ¿de qué se autoabastece?": "@ portfolio: what is it self-sufficient in?",
    "Precio FOB en la frontera (McAllen US$#).\n          En los mercados terminales el producto mexicano se vende #% más caro que en la frontera: flete, merma y margen del mayorista.": "FOB price at the border (McAllen US$#).\n          In terminal markets, Mexican product sells for #% more than at the border: freight, shrink and wholesaler margin.",
    "Precio FOB en la frontera (Nogales US$# · McAllen US$# · Otay Mesa US$#).\n          En los mercados terminales el producto mexicano se vende #% más caro que en la frontera: flete, merma y margen del mayorista.": "FOB price at the border (Nogales US$# · McAllen US$# · Otay Mesa US$#).\n          In terminal markets, Mexican product sells for #% more than at the border: freight, shrink and wholesaler margin.",
    "Precio FOB en la frontera (Nogales US$# · McAllen US$#).\n          En los mercados terminales el producto mexicano se vende #% más caro que en la frontera: flete, merma y margen del mayorista.": "FOB price at the border (Nogales US$# · McAllen US$#).\n          In terminal markets, Mexican product sells for #% more than at the border: freight, shrink and wholesaler margin.",
    "Precio FOB en la frontera (Nogales US$#).\n          En los mercados terminales el producto mexicano se vende #% más caro que en la frontera: flete, merma y margen del mayorista.": "FOB price at the border (Nogales US$#).\n          In terminal markets, Mexican product sells for #% more than at the border: freight, shrink and wholesaler margin.",
    "Precio al consumidor (PROFECO, mediana #)": "Consumer price (PROFECO, median #)",
    "Precio al consumidor por tipo de comercio": "Consumer price by store type",
    "Precio al consumidor por variedad": "Consumer price by variety",
    "Precio de mayoreo promedio en # centrales": "Average wholesale price across # wholesale markets",
    "Precio en la frontera $#/kg (US$# × #) menos flete de # km ($#/kg).\n          Es": "Border price MX$#/kg (US$# × #) minus # km of freight (MX$#/kg).\n          That is",
    "Precio llegada est.": "Est. landed price",
    "Precio medio rural (SIAP)": "Average farm-gate price (SIAP)",
    "Precio por ciudad": "Price by city",
    "Precio por mes (US$/kg)": "Price by month (US$/kg)",
    "Precios USDA": "USDA prices",
    "Precios de mayoreo": "Wholesale prices",
    "Precios de mayoreo #": "Wholesale prices #",
    "Precios diarios de mayoreo del USDA (Market News) en # mercados terminales y en los cruces de Nogales, McAllen y Otay Mesa, sin orgánicos. Precio = punto medio del rango más frecuente. La parte de origen mexicano cuenta cotizaciones, no volumen.": "Daily USDA wholesale prices (Market News) in # terminal markets and at the Nogales, McAllen and Otay Mesa border crossings, excluding organics. Price = midpoint of the most frequent range. The Mexican-origin share counts price quotes, not volume.",
    "Precios en @": "Prices in @",
    "Prefectura": "Prefecture",
    "Prefectura líder": "Leading prefecture",
    "Prefecturas grandes que no cubren ni la mitad de su demanda:": "Large prefectures that do not cover even half of their demand:",
    "Prefecturas que más importan (estimado)": "Prefectures that import the most (estimated)",
    "Presente en # centrales fuera de su estado. Cifra = precio promedio de su producto en esa central.": "Present in # wholesale markets outside its state. Figure = average price of its product at that market.",
    "Principales compradores del mundo (valor)": "Top buyers worldwide (value)",
    "Principales comunidades autónomas productoras": "Top producing autonomous communities",
    "Principales departamentos productores": "Top producing departments",
    "Principales entidades productoras": "Top producing states",
    "Principales estados productores": "Top producing states",
    "Principales estados y territorios productores": "Top producing states and territories",
    "Principales municipios productores": "Top producing municipalities",
    "Principales prefecturas productoras": "Top producing prefectures",
    "Principales productores": "Top producers",
    "Principales provincias productoras": "Top producing provinces",
    "Principales provincias y territorios productoras": "Top producing provinces and territories",
    "Principales regiones productoras": "Top producing regions",
    "Principales rutas comerciales": "Main trade routes",
    "Principales voivodatos productores": "Top producing voivodeships",
    "Producción": "Production",
    "Producción # Mt": "Production # Mt",
    "Producción # mil t": "Production #k t",
    "Producción # por provincia (# il) del sistema MEDAS de TÜİK, sumada por producto del mapa, sin estimaciones propias. Población del registro ADNKS.": "# production by province (# il) from TÜİK's MEDAS system, summed by map product, with no in-house estimates. Population from the ADNKS register.",
    "Producción # por región (periferia, NUTS #) de la Encuesta Agrícola Anual de ELSTAT (resultados finales), sin estimaciones propias. Población de Eurostat.": "# production by region (periphery, NUTS #) from ELSTAT's Annual Agricultural Survey (final results), with no in-house estimates. Population from Eurostat.",
    "Producción # t": "Production # t",
    "Producción #–# → #–#:": "Production #–# → #–#:",
    "Producción (% anual, Panorama)": "Production (% of annual, Panorama)",
    "Producción (t)": "Production (t)",
    "Producción @-@ por región del boletín El Agro en Cifras del MIDAGRI (cifras preliminares), sin estimaciones propias. @ incluye @ @, como el departamento del INEI.": "@-@ production by region from MIDAGRI's El Agro en Cifras bulletin (preliminary figures), with no in-house estimates. @ includes @ @, as does the INEI department.",
    "Producción Agrícola Municipal (PAM) del IBGE: cifras oficiales por estado, sin estimaciones propias (salvo la @, reportada en miles de frutos).": "IBGE Municipal Agricultural Production (PAM): official figures by state, with no in-house estimates (except @, reported in thousands of fruits).",
    "Producción anual por región de la Philippine Statistics Authority (suma de trimestres), sin estimaciones propias. Población del Censo de Población #": "Annual production by region from the Philippine Statistics Authority (sum of quarters), with no in-house estimates. Population from the Census of Population #",
    "Producción cosechada por región de la Statistique agricole annuelle (Agreste), sin estimaciones propias. Incluye las regiones de ultramar. Población de Eurostat.": "Harvested production by region from the Statistique agricole annuelle (Agreste), with no in-house estimates. Includes overseas regions. Population from Eurostat.",
    "Producción cosechada por región del ISTAT (campo e invernadero), sin estimaciones propias. Población residente al # de @.": "Harvested production by region from ISTAT (field and greenhouse), with no in-house estimates. Resident population as of # @.",
    "Producción de mercado fresco de USDA NASS. NASS reserva muchas cifras estatales: el resto del total nacional se reparte según la superficie del Censo Agropecuario # (marcado como estimado).": "Fresh-market production from USDA NASS. NASS withholds many state figures: the rest of the national total is allocated by area from the Census of Agriculture # (marked as estimated).",
    "Producción del año fiscal ## (@ a @) por estado, del ABS con cifras de Hort Innovation, sin estimaciones propias. Población residente estimada al # de @ de #": "Fiscal year ## production (@ to @) by state, from ABS with Hort Innovation figures, with no in-house estimates. Estimated resident population as of # @ #",
    "Producción mundial": "World production",
    "Producción nacional": "National production",
    "Producción nacional (variación)": "National production (change)",
    "Producción nacional muy pequeña: el consumo se cubre sobre todo con importaciones (@, @).": "Very small national production: consumption is covered mainly by imports (@, @).",
    "Producción oficial por provincia (시도) de la Encuesta de producción de cultivos: cosecha # para @, @ y @; # para los demás (último año con todas las provincias). Población registrada a @ de #": "Official production by province (시도) from the Crop Production Survey: # harvest for @, @ and @; # for the rest (latest year with all provinces). Registered population as of @ #",
    "Producción por provincia de la ESPAC del INEC (monocultivo más asociado), sin estimaciones propias. Población proyectada por el INEC al # de @.": "Production by province from INEC's ESPAC (monoculture plus intercropped), with no in-house estimates. Population projected by INEC as of # @.",
    "Producción por provincia de la estadística anual de superficies y producciones del MAPA, sumada por comunidad autónoma, sin estimaciones propias (salvo el @ de @, tomado de FAOSTAT).": "Production by province from MAPA's annual area and production statistics, summed by autonomous community, with no in-house estimates (except @ from @, taken from FAOSTAT).",
    "Producción por región NUTS II (versión #) del INE de @, sin estimaciones propias. Las @ no se incluyen porque el INE solo las publica a nivel nacional. Población residente estimada del INE.": "Production by NUTS II region (version #) from INE @, with no in-house estimates. @ are not included because INE only publishes them at the national level. Estimated resident population from INE.",
    "Producción regional": "Regional production",
    "Producción total por provincia de Statistics Canada, campo más invernadero. Donde una cifra provincial está suprimida por confidencialidad, el resto del total nacional se reparte según la superficie (marcado como estimado).": "Total production by province from Statistics Canada, field plus greenhouse. Where a provincial figure is suppressed for confidentiality, the rest of the national total is allocated by area (marked as estimated).",
    "Producción: SIAP #": "Production: SIAP #",
})

# ---------------------------------------------------------------------------
# Lote 4
# ---------------------------------------------------------------------------
T.update({
    "Produce #% de la región (# Mt) y aporta #% de su exportación.\n          El líder es": "Produces #% of the region's total (# Mt) and accounts for #% of its exports.\n          The leader is",
    "Produce #% de la región (# Mt) y aporta #% de su exportación.\n          Le sigue": "Produces #% of the region's total (# Mt) and accounts for #% of its exports.\n          Next is",
    "Produce #% de la región (# mil t) y aporta #% de su exportación.\n          El líder es": "Produces #% of the region's total (#k t) and accounts for #% of its exports.\n          The leader is",
    "Produce #% de la región (# mil t) y aporta #% de su exportación.\n          Le sigue": "Produces #% of the region's total (#k t) and accounts for #% of its exports.\n          Next is",
    "Produce #% del mundo (# Mt) y aporta #% de su exportación.\n          El líder es": "Produces #% of the world's total (# Mt) and accounts for #% of its exports.\n          The leader is",
    "Produce #% del mundo (# Mt) y aporta #% de su exportación.\n          Le sigue": "Produces #% of the world's total (# Mt) and accounts for #% of its exports.\n          Next is",
    "Produce #% del mundo (# mil t) y aporta #% de su exportación.\n          El líder es": "Produces #% of the world's total (#k t) and accounts for #% of its exports.\n          The leader is",
    "Producto": "Product",
    "Productor $# (#%)": "Grower $# (#%)",
    "Productos": "Products",
    "Productos ›": "Products ›",
    "Promedio anual de precio frecuente, calidad primera, # observaciones (día × origen × central).": "Annual average of the most frequent price, first quality, # observations (day × origin × market).",
    "Provincia": "Province",
    "Provincia líder": "Leading province",
    "Provincias grandes que no cubren ni la mitad de su demanda:": "Large provinces that do not cover even half of their demand:",
    "Provincias que más importan (estimado)": "Provinces that import the most (estimated)",
    "Quién abastece sus centrales (observado, SNIIM)": "Who supplies its wholesale markets (observed, SNIIM)",
    "Quién crece y quién cae": "Who is growing and who is declining",
    "Quién es Quién en los Precios": "Quién es Quién en los Precios",
    "Quién exporta (valor)": "Who exports (value)",
    "Quién importa (volumen)": "Who imports (volume)",
    "Quién la abastece (modelo)": "Who supplies it (model)",
    "Rayada": "Striped",
    "Red Delicious": "Red Delicious",
    "Red SNIIM": "SNIIM network",
    "Reducción de la intermediación mayorista (compra directa, centros de acopio, cooperativas)": "Less wholesale intermediation (direct purchasing, collection centers, cooperatives)",
    "Reducción del margen minorista (mercados sobre ruedas, venta directa, canales cortos)": "Lower retail margin (street markets, direct sales, short supply chains)",
    "Referencia: @, # kg/# lb cartons (# kg); en la frontera, @, # lb cartons.": "Reference: @, # kg/# lb cartons (# kg); at the border, @, # lb cartons.",
    "Referencia: @, # lb cartons (# kg).": "Reference: @, # lb cartons (# kg).",
    "Referencia: @, # lb cartons loose (# kg).": "Reference: @, # lb cartons loose (# kg).",
    "Referencia: @, # lb cartons loose. Flete con la tarifa del simulador (# pesos por tonelada-km). El precio FOB incluye empaque, enfriado, agente aduanal y margen del exportador, que no se descuentan aquí: es el techo de lo que podría llegarle al productor. Tipo de cambio: Reserva Federal (H.# DEXMXUS), promedio #": "Reference: @, # lb cartons loose. Freight at the simulator rate (# pesos per tonne-km). The FOB price includes packing, cooling, customs broker and exporter margin, which are not deducted here: it is the ceiling on what could reach the grower. Exchange rate: Federal Reserve (H.# DEXMXUS), # average",
    "Referencia: @, # lb cartons. Flete con la tarifa del simulador (# pesos por tonelada-km). El precio FOB incluye empaque, enfriado, agente aduanal y margen del exportador, que no se descuentan aquí: es el techo de lo que podría llegarle al productor. Tipo de cambio: Reserva Federal (H.# DEXMXUS), promedio #": "Reference: @, # lb cartons. Freight at the simulator rate (# pesos per tonne-km). The FOB price includes packing, cooling, customs broker and exporter margin, which are not deducted here: it is the ceiling on what could reach the grower. Exchange rate: Federal Reserve (H.# DEXMXUS), # average",
    "Referencia: @, #/# bushel cartons (# kg).": "Reference: @, #/# bushel cartons (# kg).",
    "Referencia: @, #/# cartons (# kg).": "Reference: @, #/# cartons (# kg).",
    "Referencia: @, cartons (# kg).": "Reference: @, cartons (# kg).",
    "Referencia: @, cartons. Flete con la tarifa del simulador (# pesos por tonelada-km). El precio FOB incluye empaque, enfriado, agente aduanal y margen del exportador, que no se descuentan aquí: es el techo de lo que podría llegarle al productor. Tipo de cambio: Reserva Federal (H.# DEXMXUS), promedio #": "Reference: @, cartons. Freight at the simulator rate (# pesos per tonne-km). The FOB price includes packing, cooling, customs broker and exporter margin, which are not deducted here: it is the ceiling on what could reach the grower. Exchange rate: Federal Reserve (H.# DEXMXUS), # average",
    "Referencia: @, flats # #-oz cups with lids (# kg).": "Reference: @, flats # #-oz cups with lids (# kg).",
    "Referencia: Apples, cartons tray pack (# kg).": "Reference: Apples, cartons tray pack (# kg).",
    "Referencia: Asparagus, # lb cartons bunched (# kg).": "Reference: Asparagus, # lb cartons bunched (# kg).",
    "Referencia: Avocados, cartons # layer (# kg).": "Reference: Avocados, cartons # layer (# kg).",
    "Referencia: Bananas, # lb cartons (# kg).": "Reference: Bananas, # lb cartons (# kg).",
    "Referencia: Broccoli, # lb cartons loose (# kg).": "Reference: Broccoli, # lb cartons loose (# kg).",
    "Referencia: Carrots, # lb sacks loose (# kg).": "Reference: Carrots, # lb sacks loose (# kg).",
    "Referencia: Cucumbers, # #/# bushel cartons (# kg).": "Reference: Cucumbers, # #/# bushel cartons (# kg).",
    "Referencia: Cucumbers, # #/# bushel cartons. Flete con la tarifa del simulador (# pesos por tonelada-km). El precio FOB incluye empaque, enfriado, agente aduanal y margen del exportador, que no se descuentan aquí: es el techo de lo que podría llegarle al productor. Tipo de cambio: Reserva Federal (H.# DEXMXUS), promedio #": "Reference: Cucumbers, # #/# bushel cartons. Freight at the simulator rate (# pesos per tonne-km). The FOB price includes packing, cooling, customs broker and exporter margin, which are not deducted here: it is the ceiling on what could reach the grower. Exchange rate: Federal Reserve (H.# DEXMXUS), # average",
    "Referencia: Eggplant, # lb cartons (# kg).": "Reference: Eggplant, # lb cartons (# kg).",
    "Referencia: Grapefruit, #/# bushel cartons (# kg).": "Reference: Grapefruit, #/# bushel cartons (# kg).",
    "Referencia: Grapes, # lb containers bagged (# kg).": "Reference: Grapes, # lb containers bagged (# kg).",
    "Referencia: Grapes, # lb containers bagged. Flete con la tarifa del simulador (# pesos por tonelada-km). El precio FOB incluye empaque, enfriado, agente aduanal y margen del exportador, que no se descuentan aquí: es el techo de lo que podría llegarle al productor. Tipo de cambio: Reserva Federal (H.# DEXMXUS), promedio #": "Reference: Grapes, # lb containers bagged. Freight at the simulator rate (# pesos per tonne-km). The FOB price includes packing, cooling, customs broker and exporter margin, which are not deducted here: it is the ceiling on what could reach the grower. Exchange rate: Federal Reserve (H.# DEXMXUS), # average",
    "Referencia: Mangoes, # kg containers (# kg).": "Reference: Mangoes, # kg containers (# kg).",
    "Referencia: Onions, Dry, # lb sacks (# kg).": "Reference: Onions, Dry, # lb sacks (# kg).",
    "Referencia: Oranges, # kg cartons (# kg).": "Reference: Oranges, # kg cartons (# kg).",
    "Referencia: Pears, # kg containers wrapped (# kg).": "Reference: Pears, # kg containers wrapped (# kg).",
    "Referencia: Potatoes, # lb cartons (# kg).": "Reference: Potatoes, # lb cartons (# kg).",
    "Referencia: Strawberries, flats # #-lb containers with lids (# kg).": "Reference: Strawberries, flats # #-lb containers with lids (# kg).",
    "Región": "Region",
    "Región líder": "Leading region",
    "Regións grandes que no cubren ni la mitad de su demanda:": "Large regions that do not cover even half of their demand:",
    "Regións que más importan (estimado)": "Regions that import the most (estimated)",
    "Rendimiento (t/ha)": "Yield (t/ha)",
    "Rendimiento vs. promedio: @": "Yield vs. average: @",
    "Reparto por provincia según la superficie de @ al aire libre (encuesta #).": "Allocated by province using open-field @ area (# survey).",
    "Reparto por provincia según la superficie de @ bajo vidrio (encuesta #).": "Allocated by province using under-glass @ area (# survey).",
    "Reparto según la superficie de @ en conjunto (arveja, @, @, chile pimiento, ejote, @, @, repollo y @) de cada departamento en el mapa de uso de la tierra # del MAGA.": "Allocated by each department's combined @ area (peas, @, @, bell pepper, green beans, @, @, cabbage and @) in MAGA's land use map #.",
    "Reporte #": "Report #",
    "Restablecer escenario": "Reset scenario",
    "Resumen": "Summary",
    "Reynosa": "Reynosa",
    "Roja": "Red",
    "Roja Sin Semilla": "Red Seedless",
    "Romanita grande": "Large Romanita",
    "Rosada": "Pink",
    "Royal Gala": "Royal Gala",
    "Ruta mostrada en el mapa": "Route shown on the map",
    "Rutas comerciales": "Trade routes",
    "SIAP #": "SIAP #",
    "SIAP reporta '@' sin separar mesa e industria (vino); el consumo per cápita es de la ficha '@ @' del Panorama. Comercio: fracción # (@ fresca; excluye pasas).": "SIAP reports '@' without separating table and processing (wine) use; per capita consumption is from the Panorama's '@ @' sheet. Trade: tariff line # (fresh @; excludes raisins).",
    "SIAP –": "SIAP –",
    "SIAP – Cierre de la producción agrícola (municipal)": "SIAP – Agricultural production year-end close (municipal)",
    "SNIIM": "SNIIM",
    "SNIIM (SE) – Mercados nacionales de @ y @": "SNIIM (SE) – National @ and @ markets",
    "SNIIM – Precios de mercados nacionales": "SNIIM – National market prices",
    "Saladette": "Saladette",
    "Salidas de países latinoamericanos según el exportador; llegadas desde fuera de la región según el importador. # Mt en las rutas registradas.": "Outflows from Latin American countries as reported by the exporter; inflows from outside the region as reported by the importer. # Mt on recorded routes.",
    "Salidas de países latinoamericanos según el exportador; llegadas desde fuera de la región según el importador. # mil t en las rutas registradas.": "Outflows from Latin American countries as reported by the exporter; inflows from outside the region as reported by the importer. #k t on recorded routes.",
    "Sangría": "Sangría",
    "Según lo que reporta cada país exportador. # Mt en las rutas registradas.": "As reported by each exporting country. # Mt on recorded routes.",
    "Según lo que reporta cada país exportador. # mil t en las rutas registradas.": "As reported by each exporting country. #k t on recorded routes.",
    "Serrano": "Serrano",
    "Si @ exporta a @": "If @ exports to @",
    "Simula sequía, helada, plaga (−) o expansión de superficie / tecnificación (+).": "Simulate drought, frost, pests (−) or area expansion / modernization (+).",
    "Simulador": "Simulator",
    "Simulador de abasto y logística": "Supply and logistics simulator",
    "Sin comercio exterior propio: la @ va en la fracción # junto con el @, que ya la tiene asignada (no se duplica).": "No foreign trade of its own: @ falls under tariff line # together with @, which already has it assigned (not double-counted).",
    "Sin comercio exterior propio: la @ va en la fracción # junto con el @, que ya la tiene asignada (no se duplica). PROFECO la registra por pieza, sin precio por kg (valor de respaldo aproximado).": "No foreign trade of its own: @ falls under tariff line # together with @, which already has it assigned (not double-counted). PROFECO records it per piece, with no price per kg (approximate fallback value).",
    "Sin dato": "No data",
    "Sin importación o es @": "No imports or is @",
    "Sin producción": "No production",
    "Sin producción relevante": "No significant production",
    "Sin semilla": "Seedless",
    "Sobreprecio por intermediación en central (% del precio rural)": "Intermediation markup at the wholesale market (% of farm-gate price)",
    "Solo @ para consumo en fresco.": "Only @ for fresh consumption.",
    "Solo @ para consumo en fresco; la mayor parte de la @ de @ va a jugo.": "Only @ for fresh consumption; most @ from @ goes to juice.",
    "Solo @; la @ va aparte.": "Only @; @ is counted separately.",
    "Solo calabacín (CBS no separa la calabaza, que la FAO sí incluye en la partida #); repartido con la superficie de cucurbitáceas al aire libre.": "Zucchini only (CBS does not separate squash, which FAO does include in item #); allocated using open-field cucurbit area.",
    "Solo el tomate para industria, que el INE publica por región. El tomate fresco (# t en #) solo tiene dato nacional y no se incluye; el comercio de la FAO sí cubre todo el tomate.": "Processing tomato only, which INE publishes by region. Fresh tomato (# t in #) only has national data and is not included; FAO trade does cover all tomatoes.",
    "Solo transporte: la ruta directa ahorra $#/kg\n        frente a pasar por la central más cercana al destino. El componente mayor del precio suele ser la intermediación (arriba).": "Transport only: the direct route saves MX$#/kg\n        compared with going through the wholesale market closest to the destination. The largest price component is usually intermediation (above).",
    "Statistics Canada #": "Statistics Canada #",
    "Stats NZ publica por región la superficie de frutales y @, no la producción: la producción nacional de FAOSTAT # se reparte según la superficie oficial de cada región (encuesta # cuando existe; censo agropecuario # para los demás cultivos). Todo es estimado. Población estimada al # de @ de #": "Stats NZ publishes fruit and @ area by region, not production: FAOSTAT # national production is allocated by each region's official area (# survey where available; # agricultural census for other crops). All figures are estimated. Estimated population as of # @ #",
    "Stats NZ · FAOSTAT": "Stats NZ · FAOSTAT",
    "Su comercio está dentro de la partida de @ de la FAO; sin datos de comercio propios.": "Its trade is included in the FAO @ item; no trade data of its own.",
    "Su producción alcanza para": "Its production is enough for",
    "Sudamérica, @, @": "South America, @, @",
    "Supermercado": "Supermarket",
    "Sus principales clientes (todas estas @ y @)": "Its main customers (all these @ and @)",
    "Sus proveedores reportan haberle vendido más de lo que @ registra como importación (# mil t); se usa la cifra mayor.": "Its suppliers report selling it more than @ records as imports (#k t); the larger figure is used.",
    "Sus proveedores reportan haberle vendido más de lo que @ registra como importación (# t); se usa la cifra mayor.": "Its suppliers report selling it more than @ records as imports (# t); the larger figure is used.",
    "Sí se autoabastece ·": "Self-sufficient ·",
    "Tampico": "Tampico",
    "Tepic (López Mateos)": "Tepic (López Mateos)",
    "Tepic (Nayarabastos)": "Tepic (Nayarabastos)",
    "Thompson": "Thompson",
    "Tienda de Conveniencia": "Convenience Store",
    "Tijuana": "Tijuana",
    "Todos": "All",
    "Toluca": "Toluca",
    "Tommy": "Tommy",
    "Torreón": "Torreón",
    "Total": "Total",
    "Transporte $#": "Transport $#",
    "Transporte + merma/kg": "Transport + shrink/kg",
    "Tuxtla Gutiérrez": "Tuxtla Gutiérrez",
    "TÜİK #": "TÜİK #",
    "UN Comtrade": "UN Comtrade",
    "US$# mil M": "US$#B",
    "US$#/kg al cruzar de @": "US$#/kg when crossing from @",
    "USDA #": "USDA #",
    "USDA AMS #": "USDA AMS #",
    "USDA NASS #": "USDA NASS #",
    "Una parte relevante se destina a jugo (exportación de jugo concentrado no incluida en fresco).": "A significant share goes to juice (concentrated juice exports are not included in fresh).",
    "Usa el Simulador": "Use the Simulator",
    "Valencia": "Valencia",
    "Valenciano": "Valenciano",
    "Varios cruces (AZ, CA, TX)": "Multiple border crossings (AZ, CA, TX)",
    "Veces su población": "Times its population",
    "Ver país": "View country",
    "Ver país…": "View country…",
    "Verde Sin Cáscara": "Green, Husked",
    "Voivodato": "Voivodeship",
    "Voivodato líder": "Leading voivodeship",
    "Voivodatos grandes que no cubren ni la mitad de su demanda:": "Large voivodeships that do not cover even half of their demand:",
    "Voivodatos que más importan (estimado)": "Voivodeships that import the most (estimated)",
    "Volumen": "Volume",
    "Vía central de abasto más cercana al destino": "Via the wholesale market closest to the destination",
    "Vía centrales de abasto": "Via wholesale markets",
    "Western": "Western",
    "Wichita": "Wichita",
    "Xalapa": "Xalapa",
    "Zapallo.": "Pumpkin (zapallo).",
    "a Europa,": "to Europe,",
    "abres # países por estados o regiones; con": "you break # countries down by state or region; with",
    "al año\n          sobre el consumo nacional. El productor mantiene su precio; parte del ahorro podría destinarse a pagarle mejor.": "per year\n          on national consumption. The grower keeps their price; part of the savings could go toward paying them more.",
    "al año en @ movido internamente.": "per year in @ moved domestically.",
    "berries, @": "berries, @",
    "chile, @, @": "chili, @, @",
    "con #%.": "with #%.",
    "consumo aparente": "apparent consumption",
    "consumo oficial": "official consumption",
    "consumo por persona al año": "consumption per person per year",
    "de cada $# llegan al productor": "of every $# reaches the grower",
    "de las cotizaciones son de origen mexicano": "of price quotes are of Mexican origin",
    "de las cotizaciones son de origen mexicano · US$#/kg": "of price quotes are of Mexican origin · US$#/kg",
    "de lo que consume es importado": "of what it consumes is imported",
    "de personas\n          (población: # M); después de exportar alcanza para": "people\n          (population: #M); after exports it is enough for",
    "del Panorama\n          Agroalimentario (calculado por el SIAP con datos del año anterior). En el simulador puede cambiarse al": "from the Panorama\n          Agroalimentario (calculated by SIAP with prior-year data). In the simulator it can be switched to",
    "del año analizado ((producción − exportación + importación) ÷ población). Cuando difieren más de #%, el balance lo señala:\n          en @ coinciden (±#%); en @, chile y @ la producción # cayó frente a # sin que bajaran las exportaciones.": "for the year analyzed ((production − exports + imports) ÷ population). When they differ by more than #%, the balance flags it:\n          for @ they match (±#%); for @, chili and @, # production fell versus # while exports did not decline.",
    "del consumo usado (ver nota de consumo), por lo que casi todos los meses aparecen en déficit.\n           Meses de cosecha más baja (menos de #% de un mes promedio):": "of the consumption used (see consumption note), so almost every month shows a deficit.\n           Lowest-harvest months (less than #% of an average month):",
    "disponible por persona al año": "available per person per year",
    "el Panorama reporta # kg por persona (datos #), pero con la producción y el comercio\n      # la disponibilidad interna alcanza para": "the Panorama reports # kg per person (# data), but with production and trade\n      # domestic availability is enough for",
    "el precio medio rural nacional ($#/kg, SIAP).": "the national average farm-gate price (MX$#/kg, SIAP).",
    "en Malla": "in Mesh Bag",
    "en el menú de color del mapa para verlo por país.": "in the map color menu to see it by country.",
    "en estos productos.": "in these products.",
    "en la lista de la izquierda. Puedes buscarlo o filtrar @ y @.": "in the list on the left. You can search for it or filter @ and @.",
    "es el principal producto de exportación: US$# mil M, #% del total de estos productos.": "is the top export product: US$#B, #% of the total for these products.",
    "es el producto donde menos llega al campo: $# de cada $# que paga el consumidor. En": "is the product where the least reaches the farm: $# of every $# the consumer pays. In",
    "exporta @ en estos productos": "exports @ in these products",
    "exportados en #": "exported in #",
    "exportados en el mundo": "exported worldwide",
    "exportados por la región": "exported by the region",
    "faltante para cubrir el consumo usado: # mil t": "shortfall to cover the consumption used: #k t",
    "importa": "imports",
    "importado (suma de países)": "imported (sum of countries)",
    "kg/persona": "kg/person",
    "la disponibilidad # quedó por debajo del consumo oficial (hasta #% menos): la cosecha bajó y la exportación se mantuvo.": "# availability fell below official consumption (up to #% less): the harvest dropped while exports held steady.",
    "la producción por entidad y el precio medio rural provienen del SIAP (cierre agrícola municipal) cuando existe data/produccion_siap.js. Exportación, importación y países provienen de la estadística oficial de comercio exterior (INEGI/SE vía UN Comtrade). Los precios de mayoreo son del SNIIM y los precios al consumidor de PROFECO. El consumo per cápita es el del Panorama Agroalimentario del SIAP y la población, la proyección CONAPO del año analizado.\n      Todas las cifras en uso provienen de fuentes oficiales; los scripts de": "production by state and the average farm-gate price come from SIAP (municipal agricultural year-end close) when data/produccion_siap.js exists. Exports, imports and countries come from official foreign trade statistics (INEGI/SE via UN Comtrade). Wholesale prices are from SNIIM and consumer prices from PROFECO. Per capita consumption is from SIAP's Panorama Agroalimentario, and population is the CONAPO projection for the year analyzed.\n      All figures in use come from official sources; the scripts in",
    "le compran a @. Precio = valor ÷ volumen importado.": "buy from @. Price = value ÷ imported volume.",
    "llega al productor": "reaches the grower",
    "llegan $#": "the grower gets $#",
    "mexicanos más (o mercado de exportación).": "more Mexicans (or the export market).",
    "modelo: # Mt (limitada al excedente)": "model: # Mt (capped at the surplus)",
    "modelo: # mil t (limitada al excedente)": "model: #k t (capped at the surplus)",
    "necesaria según modelo: # mil t": "required per model: #k t",
    "necesaria según modelo: # t": "required per model: # t",
    "nube.agricultura.gob.mx/datosAbiertos": "nube.agricultura.gob.mx/datosAbiertos",
    "o Tomate Verde": "or Tomatillo",
    "para Jugo": "for Juice",
    "para cubrir a su población.": "to cover its population.",
    "para probar sequías, rutas directas o menos intermediación, y ver el efecto en el precio.": "to test droughts, direct routes or less intermediation, and see the effect on price.",
    "para ver # municipios.": "to see # municipalities.",
    "para ver cuánto produce, o cambia a": "to see how much it produces, or switch to",
    "para ver quién lo abastece, a dónde envía su excedente y qué produce.": "to see who supplies it, where it ships its surplus and what it produces.",
    "país con más liderazgos (# productos)": "country with the most top-producer positions (# products)",
    "permiten actualizarlas a otro año.": "allow updating them to another year.",
    "personas: cubre a su población y a": "people: it covers its population and",
    "personas: le faltan": "people: it falls short by",
    "precio mayoreo": "wholesale price",
    "producción": "production",
    "producción mensual nacional (%)": "national monthly production (%)",
    "producto en que es primer productor nacional": "product where it is the top national producer",
    "productos donde @ es el primer productor": "products where @ is the top producer",
    "productos en que es autosuficiente": "products where it is self-sufficient",
    "productos en que es primer productor mundial": "products where it is the top world producer",
    "productos en que es primer productor nacional": "products where it is the top national producer",
    "productos en que es primer productor regional": "products where it is the top regional producer",
    "productos no cubren su consumo": "products do not cover their consumption",
    "registradas por el USDA al cruzar de @ en #": "recorded by USDA crossing from @ in #",
    "scripts/": "scripts/",
    "se queda en @ y": "stays in @ and",
    "segundo país con más liderazgos (#)": "second country with the most top-producer positions (#)",
    "todo el año": "year-round",
    "usa los archivos mundiales de FAOSTAT (# países; sin agregados regionales) y solo lo que reporta cada exportador.": "view uses FAOSTAT's global files (# countries; no regional aggregates) and only what each exporter reports.",
    "va a @,": "goes to @,",
    "va a Asia (FAOSTAT #).": "goes to Asia (FAOSTAT #).",
    "y # más.\n        @ tiene excedente (#×): una oportunidad de abasto.": "and # more.\n        @ has a surplus (#×): a sourcing opportunity.",
    "· Comunidad autónoma": "· Autonomous community",
    "· Departamento": "· Department",
    "· Estado": "· State",
    "· País": "· Country",
    "· Prefectura": "· Prefecture",
    "· Provincia": "· Province",
    "· Región": "· Region",
    "· Voivodato": "· Voivodeship",
    "· exportación": "· exports",
    "· importación": "· imports",
    "– selector": "– selector",
    "– vista": "– view",
    "‹ Análisis": "‹ Analysis",
    "← @": "← @",
    "⚠ La exportación oficial (# mil t)\n         es mayor o casi igual a la producción SIAP # (# mil t): las dos fuentes no cuadran\n         (posible sub-registro de producción en invernadero, o diferencias de cobertura de la fracción arancelaria).\n         Se usa el consumo per cápita de referencia y la exportación del modelo se limita al excedente.": "⚠ Official exports (#k t)\n         are greater than or nearly equal to SIAP # production (#k t): the two sources do not reconcile\n         (possible under-reporting of greenhouse production, or differences in tariff line coverage).\n         The reference per capita consumption is used and model exports are capped at the surplus.",
})


# ---------------------------------------------------------------------------
# Verificación y escritura
# ---------------------------------------------------------------------------
def fichas(s):
    return "".join(c for c in s if c in "@#")


# Títulos con el plural del nivel regional (antes se formaban como "Regións", "Comunidad autónomas")
_NIVELES = {"Estados": "States", "Departamentos": "Departments", "Provincias": "Provinces", "Regiones": "Regions",
            "Comunidades autónomas": "Autonomous communities", "Prefecturas": "Prefectures", "Voivodatos": "Voivodeships",
            "Estados y territorios": "States and territories", "Provincias y territorios": "Provinces and territories"}
EXTRA = {}
for _es, _en in _NIVELES.items():
    EXTRA[f"{_es} que más importan (estimado)"] = f"{_en} that import the most (estimated)"
    EXTRA[f"{_es} grandes que no cubren ni la mitad de su demanda:"] = f"Large {_en.lower()} that do not cover even half of their demand:"


# Plantillas de funciones añadidas después (sequía, precios de la UE, fuentes nuevas)
EXTRA.update({
    "Sequía hoy (CONAGUA)": "Drought today (CONAGUA)",
    "Riesgo de sequía": "Drought risk",
    "CONAGUA #": "CONAGUA #",
    "CONAGUA": "CONAGUA",
    "de la producción de @ está en municipios con sequía moderada o peor (corte del # de @ de #).\n        En # la zona productora (ponderada por producción) pasó #% del año en sequía moderada o peor.":
        "of @ production is in municipalities with moderate or worse drought (as of # @ #).\n        In # the producing area (production-weighted) spent #% of the year in moderate or worse drought.",
    "Sin sequía #%": "No drought #%",
    "Anormalmente seco (D#) #%": "Abnormally dry (D#) #%",
    "Sequía moderada (D#) #%": "Moderate drought (D#) #%",
    "Sequía severa (D#) #%": "Severe drought (D#) #%",
    "Sequía extrema (D#) #%": "Extreme drought (D#) #%",
    "Sequía excepcional (D#) #%": "Exceptional drought (D#) #%",
    "Sin sequía": "No drought",
    "Anormalmente seco (D#)": "Abnormally dry (D#)",
    "Sequía moderada (D#)": "Moderate drought (D#)",
    "Sequía severa (D#)": "Severe drought (D#)",
    "Sequía extrema (D#)": "Extreme drought (D#)",
    "Sequía excepcional (D#)": "Exceptional drought (D#)",
    "Monitor de Sequía de @ (CONAGUA/SMN), corte quincenal por municipio, cruzado con la producción municipal del SIAP. La sequía afecta distinto a cultivos de riego y de temporal.":
        "Drought Monitor of @ (CONAGUA/SMN), biweekly by municipality, crossed with SIAP municipal production. Drought affects irrigated and rainfed crops differently.",
    "Sequía en @": "Drought in @",
    "de su producción está en municipios con sequía moderada o peor al # de @ de #": "of its production is in municipalities with moderate or worse drought as of # @ #",
    "Sequía al ### (CONAGUA); resaltados los municipios productores de: @": "Drought as of ### (CONAGUA); producing municipalities highlighted for: @",
    "SIAP # · límites CONABIO/INEGI": "SIAP # · CONABIO/INEGI boundaries",
    "Sequía": "Drought",
    ": importaciones mensuales de @ por país de origen (UN Comtrade, reporte de @, #); calendario comercial con los embarques semanales del USDA por procedencia (National Shipping Point Trends).":
        ": monthly imports of @ by country of origin (UN Comtrade, as reported by @, #); commercial calendar from USDA weekly shipments by origin (National Shipping Point Trends).",
    "Precios en la Unión Europea": "Prices in the European Union",
    ": precio en empacadora por país productor, semanal # (Comisión Europea, Agri-food data portal); tipos de cambio promedio # de la Reserva Federal (H.#).":
        ": packing-station price by producing country, weekly # (European Commission, Agri-food data portal); average # exchange rates from the Federal Reserve (H.#).",
    ": Monitor de Sequía de @ por municipio (CONAGUA / Servicio Meteorológico Nacional), último corte quincenal, cruzado con la producción municipal del SIAP.":
        ": Drought Monitor of @ by municipality (CONAGUA / National Meteorological Service), latest biweekly cut, crossed with SIAP municipal production.",
    "Historia de # años": "#-year history",
    ": producción, exportación e importación #–# por país (FAOSTAT).": ": production, exports and imports #–# by country (FAOSTAT).",
    "Precio del productor europeo": "European grower price",
    "Precio al productor": "Grower price",
    "Comisión Europea #": "European Commission #",
    "Mediana # del precio en empacadora (lo que recibe el productor al empacar), semanal, todas las variedades sin orgánicos (en @ incluye cherry); # US$ por euro (Reserva Federal).":
        "# median packing-station price (what the grower receives at packing), weekly, all varieties excluding organic (@ includes cherry); # US$ per euro (Federal Reserve).",
    " México en la frontera con EE. UU.: US$#/kg (USDA, FOB). No incluye flete a Europa, aranceles ni certificaciones.":
        " Mexico at the U.S. border: US$#/kg (USDA, FOB). Excludes freight to Europe, tariffs and certifications.",
    "vs. México en frontera": "vs. Mexico at border",
})
# El título se pinta en dos nodos ("Mapa" + <em>Agroalimentario</em>): en inglés el orden se invierte
EXTRA.update({"Mapa": "Agri-Food", "Agroalimentario": "Map", "Buscar fruta u @": "Search fruit or @", "Buscar @ u @": "Search @ or @"})
# Acceso a mercados (etiquetas; los requisitos traen su propio texto en inglés en data/acceso.js)
EXTRA.update({
    "Acceso": "Access", "Abierto": "Open", "Con condiciones": "With conditions", "Cerrado": "Closed", "Sin dato": "No data",
    "Acceso a mercados": "Market access", "consulta ##": "checked ##", "Mercado": "Market", "Situación": "Status",
    "Arancel": "Tariff", "fuente": "source",
    "Acceso fitosanitario y arancel para producto fresco de origen @. \"Abierto\" en UE, @ y Corea significa que no figura entre los productos prohibidos ni con requisitos especiales. No incluye límites de residuos de plaguicidas, normas de comercialización ni registro de huertos. Los protocolos cambian: verificar antes de embarcar.":
        "Phytosanitary access and tariff for fresh produce of @ origin. \"Open\" in the EU, @ and Korea means it is not listed as prohibited or with special requirements. Excludes pesticide residue limits, marketing standards and orchard registration. Protocols change: verify before shipping.",
    ": USDA APHIS ACIR y USITC HTS (@); CFIA AIRS y CBSA (@); Reglamento (UE) #/# y EU Access#Markets; DEFRA y UK Trade Tariff (@); MAFF y Aduana de @; GACC y arancel de @ #; APQA y arancel de Corea. Consulta: @ de #":
        ": USDA APHIS ACIR and USITC HTS (@); CFIA AIRS and CBSA (@); Regulation (EU) #/# and EU Access#Markets; DEFRA and UK Trade Tariff (@); MAFF and Japan Customs (@); GACC and @ tariff #; APQA and Korea tariff. Checked: @ #",
    "Unión Europea": "European Union",
})
# Flete frontera → ciudad, confianza del dato y catálogo ampliado
EXTRA.update({
    "@ (estimado)": "@ (estimated)",
    "Dato oficial por región": "Official regional data", "Dato mixto: oficial y estimado": "Mixed data: official and estimated",
    "Dato estimado por región": "Estimated regional data",
    "De la frontera a cada ciudad": "From the border to each city", "Llega en": "Delivered at", "Flete": "Freight",
    "Frontera": "Border", "Mayoreo": "Wholesale", "Ciudad": "City",
    "Diferencia (% del mayoreo)": "Difference (% of wholesale)", "desde Nogales": "from Nogales", "desde McAllen": "from McAllen",
    "US$/kg. Flete = tarifa mediana # por camión refrigerado del cruce a la ciudad (USDA National Truck Rate Report) ÷ # kg por carga (# lb). Se elige el cruce que deja el producto más barato en cada ciudad. La diferencia cubre descarga, merma, financiamiento y el margen del importador y del mayorista. Referencia: @.":
        "US$/kg. Freight = # median reefer truck rate from the crossing to the city (USDA National Truck Rate Report) ÷ # kg per load (# lb). The crossing that delivers the product cheapest to each city is used. The difference covers unloading, shrink, financing and the importer's and wholesaler's margin. Reference: @.",
    "Reparto según la superficie de @ en conjunto (arveja, @, @, chile pimiento, @, @, @, repollo y @) de cada departamento en el mapa de uso de la tierra # del MAGA.":
        "Allocated by the combined area of @ (peas, @, @, bell pepper, @, @, @, cabbage and @) in each department on MAGA's # land-use map.",
    "Otros cultivos": "Other crops",
})
# ---------------------------------------------------------------------------
# Ronda 5 (septiembre 2026): pestaña Exportar, secciones plegables, modo presentación, mercado de destino y comparación.
# {t} y {usd} se expanden a todas las formas que producen los formateadores (Mt / mil t / t; mil M / M / mil).
# ---------------------------------------------------------------------------
_FORMAS = {
    "{t}": [("# Mt", "# Mt"), ("# mil t", "#k t"), ("# t", "# t")],
    "{usd}": [("US$# mil M", "US$#B"), ("US$# M", "US$# M"), ("< US$# M", "< US$# M"), ("US$# mil", "US$#k")],
}


def variantes(tabla):
    """Expande {t} y {usd} (en el mismo orden en español y en inglés) a todas sus formas."""
    salida = {}
    pendientes = list(tabla.items())
    while pendientes:
        es, en = pendientes.pop()
        marca = next((m for m in _FORMAS if m in es), None)
        if marca is None:
            salida[es] = en
            continue
        for a, b in _FORMAS[marca]:
            pendientes.append((es.replace(marca, a, 1), en.replace(marca, b, 1)))
    return salida


EXTRA.update(variantes({
    # Pestañas y secciones plegables
    "Exportar": "Export", "Exportar: @": "Export: @", "Cargando la serie…": "Loading series…", "Sin serie de FAOSTAT": "No FAOSTAT series",
    "Productor $# · mayoreo $# · consumidor $# el kg": "Grower $# · wholesale $# · consumer $# per kg",
    "Productor $# · mayoreo $# el kg": "Grower $# · wholesale $# per kg",
    "Mayor cosecha en @ · mayoreo más caro en @": "Largest harvest in @ · wholesale priciest in @",
    "Mayor cosecha en @": "Largest harvest in @",
    "#% de la producción está en municipios con sequía moderada o peor": "#% of production is in municipalities with moderate or worse drought",
    "Producción #% en diez años · exportación #%": "Production #% over ten years · exports #%",
    "Producción #% en diez años": "Production #% over ten years",
    "Primer origen: @, #% del volumen importado": "Top origin: @, #% of import volume",
    "@: #% de la producción · # de # entidades se autoabastecen": "@: #% of production · # of # states are self-sufficient",
    "# municipios producen; los # primeros suman #%": "# municipalities produce; the top # add up to #%",
    "@: #% de la producción nacional": "@: #% of national production",
    "Más importado: @, {t}": "Most imported: @, {t}",
    "Mediana US$# el kg · #% de las cotizaciones son de origen mexicano": "Median US$# per kg · #% of quotes are of Mexican origin",
    "Líder: @, #% del total · @, lugar #": "Leader: @, #% of total · @, rank #",
    "Líder: @, #% del total": "Leader: @, #% of total",
    "Crece más: @ (#%) · cae más: @ (#%)": "Fastest growth: @ (#%) · steepest drop: @ (#%)",
    # Exportar (México)
    "de la producción nacional se exporta": "of national production is exported",
    "#% va a @": "#% goes to @",
    "Precio medio de exportación: US$# el kg.": "Average export price: US$# per kg.",
    "Importación: {t} · {usd}.": "Imports: {t} · {usd}.", "Importación: {t}.": "Imports: {t}.",
    "Primer destino: @, #% del volumen": "Top destination: @, #% of volume",
    "Mejores precios: @ y @ · @ aporta #% del abasto": "Best prices: @ and @ · @ supplies #% of the market",
    "Mejores precios: @ · @ aporta #% del abasto": "Best prices: @ · @ supplies #% of the market",
    "@ aporta #% del abasto": "@ supplies #% of the market",
    "@ vende #% de lo que importa @ · rival principal: @": "@ supplies #% of @ imports · main rival: @",
    "@ vende #% de lo que importa @": "@ supplies #% of @ imports",
    "Mejor destino: @, llega en US$# y se vende en US$# el kg": "Best destination: @, lands at US$# and sells for US$# per kg",
    "{t} al año · #% por @ (Pharr, Laredo…)": "{t} a year · #% via @ (Pharr, Laredo…)",
    "{t} al año · #% por Nogales, @": "{t} a year · #% via Nogales, @",
    "{t} al año · #% por Otay Mesa, @": "{t} a year · #% via Otay Mesa, @",
    "{t} al año · #% por Calexico y San Luis": "{t} a year · #% via Calexico and San Luis",
    "{t} al año · #% por Varios cruces (AZ, CA, TX)": "{t} a year · #% via several crossings (AZ, CA, TX)",
    "{t} al año": "{t} a year",
    **{f"@: $# por kg vía {c} (#× el precio rural)": f"@: MX$# per kg via {c} (#× the rural price)" for c in ("Nogales", "McAllen", "Otay Mesa")},
    **{f"@: $# por kg vía {c}": f"@: MX$# per kg via {c}" for c in ("Nogales", "McAllen", "Otay Mesa")},
    **{f"Si @ exporta a @: $# por kg vía {c} (#× el precio rural) → Exportar": f"If @ exports to the @: MX$# per kg via {c} (#× the rural price) → Export" for c in ("Nogales", "McAllen", "Otay Mesa")},
    **{f"Si @ exporta a @: $# por kg vía {c} → Exportar": f"If @ exports to the @: MX$# per kg via {c} → Export" for c in ("Nogales", "McAllen", "Otay Mesa")},
    "Cruce": "Crossing", "Neto $/kg": "Net $/kg",
    "Abierto en # y con condiciones en # de # mercados": "Open in # and with conditions in # of # markets",
    "Abierto en # y con condiciones en # de # mercados · cerrado en": "Open in # and with conditions in # of # markets · closed in",
    "Abierto en # de # mercados": "Open in # of # markets", "Abierto en # de # mercados · cerrado en": "Open in # of # markets · closed in",
    "Con condiciones en # de # mercados": "With conditions in # of # markets", "Con condiciones en # de # mercados · cerrado en": "With conditions in # of # markets · closed in",
    "Sin acceso abierto en los # mercados": "No open access in the # markets",
    "Mayor compra fuera de @: @, {usd}": "Largest purchases outside @: @, {usd}",
    "le compran a @. Precio = valor ÷ volumen importado. Toca un país para ver su mercado.":
        "buy from @. Price = value ÷ imported volume. Tap a country to see its market.",
    "le compran a @, según lo que reporta cada comprador. Precio = valor ÷ volumen importado. Toca un país para ver su mercado.":
        "buy from @, as reported by each buyer. Price = value ÷ imported volume. Tap a country to see its market.",
    # el <b>no</b> de esa misma frase queda como nodo aparte: "…how much of that they do" + "not" + "buy from…"
    "no": "not",
    "@ →": "@ →",
    "Más alto: @, US$# el kg · @ en la frontera, US$#": "Highest: @, US$# per kg · @ at the border, US$#",
    "Más alto: @, US$# el kg": "Highest: @, US$# per kg",
    "Productor en @, US$# el kg · @ en la frontera, US$#": "Grower in @, US$# per kg · @ at the border, US$#",
    "Productor en @, US$# el kg": "Grower in @, US$# per kg",
    "vs. @ en frontera": "vs. @ at border",
    "Mediana # del precio en empacadora (lo que recibe el productor al empacar), semanal, todas las variedades sin orgánicos (en @ incluye cherry); # US$ por euro (Reserva Federal). @ en la frontera con @: US$#/kg (USDA, FOB). No incluye flete a Europa, aranceles ni certificaciones.":
        "# median packing-station price (what the grower receives at packing), weekly, all varieties excluding organic (@ includes cherry); # US$ per euro (Federal Reserve). @ at the @ border: US$#/kg (USDA, FOB). Excludes freight to Europe, tariffs and certifications.",
    # Exportar (Latinoamérica y Mundo)
    "Precio medio de exportación por kg": "Average export price per kg",
    "@: {usd} · #% del mundo": "@: {usd} · #% of the world", "@: {usd} · #% de la región": "@: {usd} · #% of the region",
    "Exporta {t} a US$# el kg.": "Exports {t} at US$# per kg.",
    "Exporta {t} a US$# el kg e importa {t}.": "Exports {t} at US$# per kg and imports {t}.",
    "Exporta {t}.": "Exports {t}.", "Exporta {t} e importa {t}.": "Exports {t} and imports {t}.",
    "Primer exportador: @, #% del valor": "Top exporter: @, #% of value",
    "Primer comprador: @, {t}": "Top buyer: @, {t}",
    "Mayor ruta: @ → @, {t}": "Largest route: @ → @, {t}",
    # Exportar (vistas por país)
    "Comercio exterior: @ en @": "Foreign trade: @ in @",
    "Qué compra y vende @, cuánto le vende @ y en qué condiciones.": "What @ buys and sells, how much @ sells to it and on what terms.",
    "Importación · {usd} · #% de su consumo": "Imports · {usd} · #% of its consumption",
    "Exportación · {usd}": "Exports · {usd}",
    "@ le vende {t}": "@ sells it {t}", "@ no le vende": "@ does not sell to it",
    "{usd}, #% de su consumo y #% de lo que importa.": "{usd}, #% of its consumption and #% of its imports.",
    "Matriz bilateral de FAOSTAT #": "FAOSTAT bilateral matrix #",   # el punto final queda dentro de la cifra
    "Importación · — · #% de su consumo": "Imports · — · #% of its consumption",
    "Sin datos de comercio de FAOSTAT para este producto: el balance supone que lo producido se consume en el país.":
        "No FAOSTAT trade data for this product: the balance assumes what is produced is consumed in the country.",
    "Primer proveedor: @, #% del volumen": "Top supplier: @, #% of volume",
    "Primer destino: @, {usd}": "Top destination: @, {usd}",
    "Acceso de @ a este mercado": "@'s access to this market",
    "Acceso fitosanitario y arancel para producto fresco de origen @. No incluye límites de residuos ni normas de comercialización.":
        "Phytosanitary access and tariff for fresh produce of @ origin. Excludes residue limits and marketing standards.",
    "Ver el mercado de @ como comprador: qué importa y a quién le compra →": "See @ as a buyer market: what it imports and who it buys from →",
    "Fuentes y metodología": "Sources and methodology",
    "Modo presentación": "Presentation mode",
    "Más opciones": "More options",
}))

# Vista por mercado de destino (js/mercado.js)
_FUENTE_MERCADO = {}
for _e_es, _e_en in (("", ""), (" (donde no reporta, lo que declaran sus proveedores)", " (where it does not report, what its suppliers declare)")):
    for _n_es, _n_en in (("", ""), (" Este país no está entre los # mercados con revisión de acceso.", " This country is not among the # markets with an access review.")):
        _FUENTE_MERCADO['Fuente: FAOSTAT, matriz detallada de comercio # según lo que reporta @ como importador{E}. Precio = valor ÷ volumen importado.{N}'.replace("{E}", _e_es).replace("{N}", _n_es)] = 'Source: FAOSTAT detailed trade matrix #, as reported by @ as importer{E}. Price = value ÷ imported volume.{N}'.replace("{E}", _e_en).replace("{N}", _n_en)
EXTRA.update(_FUENTE_MERCADO)
EXTRA.update(variantes({
    "← Exportar": "← Export", "· Mercado de destino": "· Destination market", "@ como comprador": "@ as a buyer",
    "Lo que reporta @ como importación, en # @ y @ del mapa.": "What @ reports as imports, across # @ and @ on the map.",
    "Ver un mercado de destino": "See a destination market",
    "Qué importa un país, a quién le compra, cuánto paga y dónde tiene oportunidad @.": "What a country imports, who it buys from, what it pays and where @ has an opening.",
    "Elige un país comprador…": "Choose a buyer country…",
    "importa al año ({t}) · US$# el kg en promedio": "imports a year ({t}) · US$# per kg on average",
    "le compra a @ ({usd}) · lugar # entre sus proveedores": "bought from @ ({usd}) · rank # among its suppliers",
    "le compra a @ ({usd})": "bought from @ ({usd})",
    "# productos con oportunidad": "# products with an opening", "Sin oportunidades claras": "No clear openings",
    "Compra {usd} fuera de @ en productos que @ ya exporta y que puede venderle.": "It buys {usd} outside @ in products @ already exports and could sell it.",
    "En lo que @ exporta, este mercado ya le compra a @, compra poco o tiene el acceso cerrado.": "In what @ exports, this market already buys from @, buys little or is closed.",
    "Productos con oportunidad para @": "Products with an opening for @",
    "@: {usd} fuera de @": "@: {usd} outside @",
    "Paga US$# el kg, #× el precio medio de exportación de @": "Pays US$# per kg, #× @'s average export price",
    "Paga US$# el kg, #× el precio medio de exportación de @; @ ya le vende #%": "Pays US$# per kg, #× @'s average export price; @ already supplies #%",
    "Paga US$# el kg, #× el precio medio de exportación de @; @ ya le vende <#%": "Pays US$# per kg, #× @'s average export price; @ already supplies <#%",
    "Paga US$# el kg": "Pays US$# per kg", "Paga US$# el kg; @ ya le vende #%": "Pays US$# per kg; @ already supplies #%",
    "Productos que @ compra a otros proveedores por al menos US$# M, que @ ya exporta (al menos US$# M al año) y sin acceso cerrado para @. Se ordenan por lo que compra fuera de @ y por lo que paga frente al precio medio de exportación de @; \"con condiciones\" pesa menos. Toca un producto para verlo en el mapa.":
        "Products @ buys from other suppliers for at least US$# M, that @ already exports (at least US$# M a year) and not closed to @. Ranked by what it buys outside @ and by what it pays versus @'s average export price; \"with conditions\" weighs less. Tap a product to see it on the map.",
    "Compra fuera de @": "Purchases outside @",
    "@ vende #% · primer proveedor: @": "@ supplies #% · top supplier: @", "@ vende <#% · primer proveedor: @": "@ supplies <#% · top supplier: @",
    "importa ({t})": "imports ({t})", "paga por kilo · @ exporta a US$# en promedio": "paid per kilo · @ exports at US$# on average", "paga por kilo": "paid per kilo",
    "A quién se lo compra": "Who it buys from", "Acceso para @": "Access for @", "Qué importa": "What it imports",
    "Lo que más compra: @, {usd}": "Largest purchase: @, {usd}", "Importa": "Imports", "Primer proveedor": "Top supplier",
    "A quién le compra": "Who it buys from", "Primer proveedor: @, #% del valor": "Top supplier: @, #% of value",
    "Suma de los productos del mapa, por valor. En @, @.": "Sum of the map's products, by value. In @, @.",
    "Acceso y aranceles para @": "Access and tariffs for @",
    "Abierto en # con condiciones en # y cerrado en # productos": "Open in # with conditions in # and closed in # products",
    "Revisión de acceso fitosanitario y arancel para producto fresco de origen @ (##). En la pestaña Exportar de cada producto está el requisito y la fuente.":
        "Phytosanitary access and tariff review for fresh produce of @ origin (##). Each product's Export tab has the requirement and the source.",
    "Sin registros de importación de estas frutas y hortalizas en FAOSTAT # (solo se incluyen países que compran al menos US$# M al año).":
        "No import records for these fruits and vegetables in FAOSTAT # (only countries buying at least US$# M a year are included).",
    "Cargando el mercado de @…": "Loading the @ market…",
}))
# Comparar lado a lado (js/comparar.js)
EXTRA.update(variantes({
    "Comparar lado a lado": "Side-by-side comparison", "Dos países": "Two countries", "Dos productos": "Two products", "Dos estados": "Two states",
    "Qué comparar": "What to compare", "Intercambiar A y B": "Swap A and B", "Descargar comparación en PDF": "Download comparison as PDF",
    "Cerrar comparación": "Close comparison", "Collecta · Mapa Agroalimentario": "Collecta · Agri-Food Map", "Indicador": "Indicator",
    "@ y @ en @": "@ and @ in @", "sin dato": "no data",
    "producción # · lugar # mundial": "# production · world rank #", "producción #": "# production",
    "producción SIAP # · lugar # nacional": "SIAP # production · national rank #", "producción SIAP #": "SIAP # production",
    "Superficie cosechada": "Harvested area", "Rendimiento": "Yield", "Valor exportado": "Export value",
    "Parte de la exportación mundial": "Share of world exports", "Lugar como exportador": "Rank as exporter",
    "Precio medio de exportación": "Average export price", "Disponible por persona": "Available per person",
    "Producción en # años": "Production over # years", "Exportación en # años": "Exports over # years",
    "Lugar mundial en producción": "World rank in production", "Parte de la producción nacional": "Share of national production",
    "Valor de la producción": "Production value", "Precio medio rural": "Average farm-gate price",
    "Demanda de su población": "Demand of its population", "Producción en municipios con sequía": "Production in municipalities in drought",
    "Producción de @": "@ production", "Exportación de @": "@ exports", "Producción en @": "Production in @", "Rendimiento (t/ha)": "Yield (t/ha)",
    "Producción en @ · índice, primeros dos años = #": "Production in @ · index, first two years = #",
    "Exportación de @ · índice, primeros dos años = #": "Exports of @ · index, first two years = #",
    "Producción de @ · índice, primeros dos años = #": "@ production · index, first two years = #",
    "FAOSTAT # y serie #–# En la columna con el valor mayor, la cifra se resalta. Cambio en # años: promedio de los dos primeros años contra los dos últimos. Las cifras de la FAO para @ pueden diferir de las del SIAP.":
        "FAOSTAT # and series #–# The larger value in each row is highlighted. Change over # years: average of the first two years versus the last two. FAO figures for @ may differ from SIAP's.",
    "FAOSTAT # y serie #–# Como los volúmenes de dos productos son muy distintos, las gráficas muestran un índice (promedio de los dos primeros años = #); las toneladas están en la tabla.":
        "FAOSTAT # and series #–# Since two products differ greatly in volume, the charts show an index (average of the first two years = #); tonnes are in the table.",
    "SIAP, cierre de la producción agrícola municipal #–# sumado por estado; población CONAPO; sequía: Monitor de Sequía de CONAGUA (último corte) sobre la producción municipal. Autosuficiencia y demanda con el consumo per cápita del mapa.":
        "SIAP municipal crop production closing #–# summed by state; CONAPO population; drought: CONAGUA Drought Monitor (latest cut) over municipal production. Self-sufficiency and demand use the map's per-capita consumption.",
    "Cargando la serie de # años del SIAP…": "Loading SIAP's #-year series…",
    "Sin datos de FAOSTAT para @ en estos países.": "No FAOSTAT data for @ in these countries.",
}))
# Embarques semanales y pronóstico (js/embarques.js)
_METODO_ES = "Método: la misma semana en años anteriores (USDA, desde #) ajustada por cómo vienen las últimas cuatro semanas frente a esas mismas semanas de otros años. Precio de referencia: {R}. No anticipa heladas, plagas, cambios de aranceles ni choques de demanda. Calculado el ###"
_METODO_EN = "Method: the same week in previous years (USDA, since #) adjusted by how the last four weeks compare with those same weeks in other years. Reference price: {R}. It does not anticipate frosts, pests, tariff changes or demand shocks. Calculated on ###"
_EMB_ES = "USDA AMS, embarques semanales por zona de origen (reporte National Shipping Point Trends; # cwt = # t), desde @ de # No cubre toda la producción: solo los distritos y cruces que reporta el USDA. "
_EMB_EN = "USDA AMS, weekly shipments by origin area (National Shipping Point Trends report; # cwt = # t), since @ # It does not cover all production: only the districts and crossings the USDA reports. "
EXTRA.update({
    _EMB_ES + "En el mapa, círculos del tamaño de lo embarcado esa semana; mueve la semana para ver cómo cambia el abasto.":
        _EMB_EN + "On the map, circles sized by that week's shipments; move the week to see how supply changes.",
    _EMB_ES + "El USDA no dice de qué estado de @ viene lo que cruza.": _EMB_EN + "The USDA does not say which @ state the crossings come from.",
})
EXTRA.update(variantes({
    "Embarques de la semana (USDA)": "Shipments this week (USDA)", "Embarques": "Shipments",
    "Embarques de la semana por zona de origen, cruce y puerto (USDA)": "Weekly shipments by origin area, crossing and port (USDA)",
    "Quién abastece a @ cada semana": "Who supplies the @ each week", "Semana del # @ #": "Week of # @ #", "Semana del": "Week of",
    "Semana del # @ #: {t}, #% de @": "Week of # @ #: {t}, #% from @", "Semana": "Week", "Año anterior": "Previous year", "Origen": "Origin",
    "embarcadas esa semana": "shipped that week", "embarcadas esa semana · #% contra la misma semana de #": "shipped that week · #% versus the same week of #",
    "cruzó de @ · @ #% · importación #%": "crossed from @ · @ #% · imports #%", "cruzó de @": "crossed from @",
    "Mixto (CA/AZ y cruces)": "Mixed (CA/AZ and crossings)", "Importación": "Imports",
    "Pronóstico de # semanas": "#-week forecast", "Pronóstico de # semanas en @": "#-week forecast in the @",
    "Precio US$/kg": "Price US$/kg", "Precio observado (US$/kg)": "Observed price (US$/kg)", "Pronóstico y banda #–#%": "Forecast and #–#% band",
    "Qué tan bueno es:": "How good it is:",
    "Es un error alto: úsalo solo como orientación.": "That is a high error: use it only as a guide.",
    "Sirve para anticipar la tendencia, no el precio exacto.": "Useful to anticipate the trend, not the exact price.",
    "Sin historia suficiente del USDA para pronosticar este producto.": "Not enough USDA history to forecast this product.",
    "Sin historia suficiente para pronosticar": "Not enough history to forecast",
    "Precio en # semanas: US$# el kg (#% contra la última semana)": "Price in # weeks: US$# per kg (#% versus the last week)",
    "Pronóstico de # semanas y precio": "#-week forecast and price",
    "El USDA no reporta embarques semanales de este producto.": "The USDA does not report weekly shipments for this product.",
    "Cargando embarques del USDA…": "Loading USDA shipments…", "No se pudieron cargar los embarques.": "Shipments could not be loaded.",
}))
for _r in ("—", "@ · @ (mayoreo en Los Ángeles, Chicago y Nueva York)", "@ · @ (FOB en la frontera)", "— (FOB en la frontera)", "— (mayoreo en Los Ángeles, Chicago y Nueva York)"):
    _en = _r.replace("(mayoreo en Los Ángeles, Chicago y Nueva York)", "(wholesale in Los Angeles, Chicago and New York)").replace("(FOB en la frontera)", "(FOB at the border)")
    EXTRA[_METODO_ES.replace("{R}", _r)] = _METODO_EN.replace("{R}", _en)
# Origen estimado por estado de lo que cruza (js/embarques.js)
EXTRA["De qué estados viene lo que cruzó (estimado)"] = "Which states the crossings came from (estimated)"
for _aut_es, _aut_en in (("", ""), ("; solo estados autorizados para exportar a @", "; only states authorized to export to the @")):
    for _ruta in ("@", "Nogales", "Otay Mesa", "Calexico/San Luis"):
        for _base_es, _base_en in (("(producción SIAP # menos su consumo)", "(SIAP # production minus own consumption)"),
                                   ("(cosecha del mes según el avance mensual del SIAP # menos su consumo)", "(that month's harvest from SIAP's # monthly progress report, minus own consumption)")):
            EXTRA["Estimación, no registro: el USDA reporta el cruce, no el estado de origen. Se reparte lo que cruzó cada semana entre los estados con excedente " + _base_es + " según su cercanía a cada cruce" + _aut_es + ". Principal ruta de @: " + _ruta + "."] = (
                "An estimate, not a record: the USDA reports the crossing, not the state of origin. Each week's crossings are split among states with a surplus " + _base_en + " by their proximity to each crossing" + _aut_en + ". Main route for @: " + _ruta + ".")
# Pronóstico: frases separadas (js/embarques.js)
EXTRA.update({
    "Probado sobre los dos últimos años, se equivocó en promedio #% a # semana, #% a # semanas, #% a # semanas.": "Tested over the last two years, it missed on average by #% at # week, #% at # weeks, #% at # weeks.",
    "Probado sobre los dos últimos años, se equivocó en promedio #% a # semana, #% a # semanas.": "Tested over the last two years, it missed on average by #% at # week, #% at # weeks.",
    "Suponer que el precio no cambia se equivoca #%, #%, #%.": "Assuming the price does not change misses by #%, #%, #%.",
    "Suponer que el precio no cambia se equivoca #%, #%.": "Assuming the price does not change misses by #%, #%.",
    "La estacionalidad mejora el pronóstico a partir de la semana #; antes se usa el último precio.": "Seasonality improves the forecast from week #; before that, the last price is used.",
    "En este producto la estacionalidad no mejora a la referencia: se muestra el último precio.": "For this product seasonality does not beat the benchmark: the last price is shown.",
    "El error es alto: úsalo solo como orientación.": "The error is high: use it only as a guide.",
    "Nivel reciente: #× lo normal para estas semanas.": "Recent level: #× normal for these weeks.",
    "Oferta: la misma semana en años anteriores ajustada por el nivel reciente, sin prueba de error.": "Supply: the same week in previous years adjusted by the recent level, not error-tested.",
    "Precio: la misma semana en años anteriores (USDA, desde #) ajustada por cómo vienen las últimas cuatro semanas frente a esas mismas semanas de otros años.":
        "Price: the same week in previous years (USDA, since #) adjusted by how the last four weeks compare with those same weeks in other years.",
    "Precio de referencia:": "Reference price:",
    "(mayoreo en @, @ y @).": "(wholesale in @, @ and @).", "(FOB en la frontera).": "(FOB at the border).",
    "No anticipa heladas, plagas, cambios de aranceles ni choques de demanda.": "It does not anticipate frosts, pests, tariff changes or demand shocks.",
    "Calculado el ###": "Calculated on ###",
})
# Alerta de oferta (js/alerta.js)
_NIV = {"Riesgo alto de sobreoferta": "High risk of oversupply", "Más oferta que en años anteriores": "More supply than in previous years",
        "Oferta similar": "Similar supply", "Menos oferta que en años anteriores": "Less supply than in previous years",
        "Posible escasez": "Possible shortage", "Sin señal": "No signal"}
EXTRA.update(_NIV)
for _es, _en in _NIV.items():
    EXTRA[_es + ": superficie por cosechar #% contra el promedio #–#"] = _en + ": area left to harvest #% versus the #–# average"
    EXTRA[_es + ": producción a la fecha #% contra el promedio #–#"] = _en + ": production to date #% versus the #–# average"
    EXTRA[_es + ": superficie por cosechar — contra el promedio #–#"] = _en + ": area left to harvest — versus the #–# average"
    EXTRA[_es + ": producción a la fecha — contra el promedio #–#"] = _en + ": production to date — versus the #–# average"
_NOTA_A = "SIAP, Avance de Siembras y Cosechas, situación al # de @ de # contra el promedio de los dos años anteriores al mismo corte (ciclos otoño-invierno y primavera-verano más perennes; riego y temporal). "
_NOTA_A_EN = "SIAP Planting and Harvest Progress, status as of # @ # versus the average of the two previous years at the same cut-off (fall-winter and spring-summer cycles plus perennials; irrigated and rainfed). "
_NOTA_C = " Sin señal cuando la base es muy chica (menos de # ha por cosechar o # t). Mide oferta, no anticipa precios: en una prueba con #–# esta señal no anticipó el precio de mayoreo en @. No considera rendimientos, clima ni demanda. En el mapa, elige"
_NOTA_C_EN = " No signal when the base is very small (under # ha left to harvest or # t). It measures supply and does not anticipate prices: in a #–# test this signal did not anticipate wholesale prices in the @. It ignores yields, weather and demand. On the map, choose"
EXTRA[_NOTA_A + "La superficie por cosechar (sembrada − cosechada − siniestrada) es lo que falta por salir al mercado en los próximos meses." + _NOTA_C] = (
    _NOTA_A_EN + "The area left to harvest (planted − harvested − lost) is what still has to reach the market in the coming months." + _NOTA_C_EN)
EXTRA[_NOTA_A + "En perennes la señal es la producción acumulada a la fecha." + _NOTA_C] = (
    _NOTA_A_EN + "For perennials the signal is cumulative production to date." + _NOTA_C_EN)
EXTRA.update(variantes({
    "Oferta por venir (SIAP)": "Supply ahead (SIAP)", "Oferta por venir": "Supply ahead", "para verlo por estado.": "to see it by state.",
    "Oferta por venir vs. #–#: @": "Supply ahead vs. #–#: @", "≥ #% (riesgo de sobreoferta)": "≥ #% (oversupply risk)",
    "#% a #%": "#% to #%", "Similar (±#%)": "Similar (±#%)", "≤ #% (posible escasez)": "≤ #% (possible shortage)",
    "SIAP, avance al # de @ de #": "SIAP, progress as of # @ #", "Alerta de oferta · SIAP al # de @ de #": "Supply alert · SIAP as of # @ #",
    "Lo que viene en los próximos meses": "What is coming in the next months",
    "Cíclicos: superficie sembrada que falta por cosechar; perennes: producción a la fecha; contra el promedio #–# al mismo corte. Detalle por estado en la pestaña Producto.":
        "Seasonal crops: planted area still to be harvested; perennials: production to date; versus the #–# average at the same cut-off. State detail in the Product tab.",
    "Siembras y cosechas: alerta de oferta": "Planting and harvest: supply alert",
    "Superficie por cosechar: # ha, #% contra el promedio #–# al mismo corte.": "Area left to harvest: # ha, #% versus the #–# average at the same cut-off.",
    "Producción a la fecha: {t}, #% contra el promedio #–# al mismo corte.": "Production to date: {t}, #% versus the #–# average at the same cut-off.",
    "Al # de @": "As of # @", "Producción a la fecha": "Production to date", "Señal": "Signal",
    "Sembrada (ha)": "Planted (ha)", "Cosechada (ha)": "Harvested (ha)", "Siniestrada (ha)": "Lost (ha)", "Por cosechar (ha)": "Left to harvest (ha)",
    "Por cosechar": "Left to harvest", "Por estado": "By state", "vs. #–#": "vs. #–#",
    "El avance mensual del SIAP no incluye este producto.": "SIAP's monthly progress report does not include this product.",
}))
# Origen por estado de lo que cruza (js/embarques.js, registro de la SE)
for _p_es, _p_en in (("", ""), (" (el mes de esta semana aún no se publica)", " (this week's month is not published yet)")):
    for _a_es, _a_en in (("", ""), ("; solo estados autorizados para exportar a @", "; only states authorized to export to the @")):
        EXTRA["El USDA reporta el cruce, no el estado de origen. Se reparte según lo que la Secretaría de Economía registra que cada estado exportó a @ en @ de #" + _p_es + ", en valor y por domicilio del exportador; cada estado se asigna a los cruces por cercanía" + _a_es + ". Principal ruta de @:"] = (
            "The USDA reports the crossing, not the state of origin. It is split according to what Mexico's Ministry of Economy records each state exported to the @ in @ #" + _p_en + ", by value and by the exporter's address; each state is assigned to crossings by proximity" + _a_en + ". Main route for @:")
# Ronda 6 (octubre de 2026): neto semanal, pronóstico SNIIM, resumen ejecutivo, frescura, carga diferida, ENIGH, SMN
EXTRA.update({
    # resumen ejecutivo
    "# Mt al año, #% en @": "# Mt a year, #% in @", "# mil t al año, #% en @": "# thousand t a year, #% in @", "# t al año, #% en @": "# t a year, #% in @",
    "exporta #%, #% de eso a @": "exports #%, #% of it to @", "exporta #%": "exports #%",
    "produce más de lo que consume": "produces more than it consumes", "produce lo que consume": "produces what it consumes",
    "importa #% de lo que consume": "imports #% of what it consumes",
    "oferta por venir mucho mayor que en años anteriores (#%)": "supply ahead much larger than in previous years (#%)",
    "oferta por venir mayor que en años anteriores (#%)": "supply ahead larger than in previous years (#%)",
    "oferta por venir similar a años anteriores (#%)": "supply ahead similar to previous years (#%)",
    "oferta por venir similar a años anteriores (±#%)": "supply ahead similar to previous years (±#%)",
    "oferta por venir menor que en años anteriores (#%)": "supply ahead smaller than in previous years (#%)",
    "oferta por venir mucho menor que en años anteriores (#%)": "supply ahead much smaller than in previous years (#%)",
    # frescura
    "Qué tan al día están los datos": "How up to date the data are", "Fuente": "Source", "Datos hasta": "Data through", "Se publica": "Published",
    "Al día": "Up to date", "Atrasado": "Behind schedule",
    "cada día": "daily", "cada semana": "weekly", "cada quincena": "every two weeks", "cada mes": "monthly", "cada año": "yearly",
    "\"Al día\" = la fuente no ha publicado nada más reciente según su calendario habitual (incluido su retraso normal de publicación). Revisado el # @ #; se actualiza con":
        "\"Up to date\" = the source has not published anything newer according to its usual schedule (including its normal publication lag). Checked on # @ #; refreshed with",
    "semana del # de @": "week of # @", "año #": "year #", "datos # publicado en #": "# data, published in #", "emitido el # de @": "issued on # @",
    "USDA: embarques semanales y precio FOB en la frontera": "USDA: weekly shipments and FOB border price",
    "CNE: diésel por estado": "CNE: diesel by state", "Reserva Federal: tipo de cambio": "Federal Reserve: exchange rate",
    "SIAP: avance de siembras y cosechas": "SIAP: planting and harvest progress",
    "Secretaría de Economía: exportación por estado": "Ministry of Economy: exports by state",
    "SNIIM: precio semanal de mayoreo": "SNIIM: weekly wholesale price", "SMN: pronóstico de helada y lluvia": "SMN: frost and rain forecast",
    "CONAGUA: Monitor de Sequía": "CONAGUA: Drought Monitor", "SIAP: cierre de la producción agrícola": "SIAP: final crop production",
    "Comercio exterior (INEGI/SE vía UN Comtrade)": "Foreign trade (INEGI/SE via UN Comtrade)",
    "SNIIM: precios de mayoreo del año": "SNIIM: wholesale prices for the year", "PROFECO: precios al consumidor": "PROFECO: consumer prices",
    "UN Comtrade: importaciones de @": "UN Comtrade: @ imports", "Comisión Europea: precios en la UE": "European Commission: EU prices",
    "SIAP: Panorama Agroalimentario (consumo)": "SIAP: Agri-Food Outlook (consumption)",
    "FAOSTAT (FAO): producción y comercio mundial": "FAOSTAT (FAO): world production and trade",
    # carga diferida
    "Ábrela para ver diez años de producción y comercio": "Open it to see ten years of production and trade",
    "Ábrela para ver el pronóstico de las próximas # semanas": "Open it to see the forecast for the next # weeks",
    "Ábrela para ver quién abastece a @ semana a semana": "Open it to see who supplies the @ week by week",
    # neto semanal
    "Por semana": "By week", "semana del # @, por @": "week of # @, via @", "semana del # @, por Otay Mesa": "week of # @, via Otay Mesa",
    "semana del # @, por Nogales": "week of # @, via Nogales",
    "mejor ventana para vender: $#/kg neto típico, #% arriba del promedio de su temporada": "best window to sell: $#/kg typical net, #% above its season average",
    "mejor ventana para vender: $#/kg neto típico": "best window to sell: $#/kg typical net",
    "Típico (mediana #–#)": "Typical (median #–#)", "Últimos # meses": "Last # months", "Cosecha en @": "Harvest in @",
    "Pesos por kg: precio FOB semanal del producto mexicano en cada cruce (USDA) × tipo de cambio de esa semana, menos el flete al cruce que más deja.":
        "Pesos per kg: weekly FOB price of Mexican produce at each crossing (USDA) × that week's exchange rate, minus freight to the crossing that pays best.",
    "Diésel en @ (CNE, @ de #): $# el litro, #% arriba del promedio nacional de # ($#).": "Diesel in @ (CNE, @ #): $# per liter, #% above the # national average ($#).",
    "Diésel en @ (CNE, @ de #): $# el litro, #% abajo del promedio nacional de # ($#).": "Diesel in @ (CNE, @ #): $# per liter, #% below the # national average ($#).",
    "Flete de # pesos por tonelada-km: la tarifa del simulador con el diésel como #% del costo.": "Freight of # pesos per tonne-km: the simulator rate with diesel as #% of the cost.",
    "La mejor ventana se busca solo en los meses en que el estado cosecha (avance mensual del SIAP).": "The best window is searched only in the months the state harvests (SIAP monthly progress).",
    "Sin calendario de cosecha del estado: la ventana se busca en todo el año.": "No harvest calendar for the state: the window is searched over the whole year.",
    "Es un techo: el FOB incluye empaque, enfriado, agente aduanal y margen del exportador.": "It is a ceiling: the FOB includes packing, cooling, customs broker and exporter margin.",
    # pronóstico SNIIM
    "Pronóstico de # semanas en las centrales": "#-week forecast in wholesale markets", "Precio $/kg": "Price $/kg", "Precio observado ($/kg)": "Observed price ($/kg)",
    "Precio en # semanas: $# el kg (#% contra la última semana)": "Price in # weeks: $# per kg (#% versus last week)",
    "Cargando precios del SNIIM…": "Loading SNIIM prices…", "No se pudo cargar el pronóstico.": "The forecast could not be loaded.",
    "El SNIIM no tiene historia suficiente de este producto para pronosticar.": "SNIIM does not have enough history for this product to forecast.",
    "Precio frecuente de": "Most frequent price of",
    "(primera calidad), mediana semanal de todas las centrales de abasto que reporta el SNIIM, en pesos por kg.": "(first grade), weekly median across all wholesale markets reported by SNIIM, in pesos per kg.",
    "Método: la misma semana en años anteriores (desde #) ajustada por cómo vienen las últimas cuatro semanas frente a esas mismas semanas de otros años; en cada semana del horizonte se usa ese método o el último precio, el que haya acertado más en la prueba.":
        "Method: the same week in previous years (since #) adjusted by how the last four weeks compare with those same weeks in other years; for each week of the horizon it uses that method or the last price, whichever was more accurate in the test.",
    # ENIGH
    "Consumo por estado": "Consumption by state", "Según la ENIGH #: cada estado con su consumo por persona": "Per ENIGH #: each state with its own per-capita consumption",
    "Igual en todo el país": "Same across the country", "consume por persona #% del promedio nacional (ENIGH)": "consumes per person #% of the national average (ENIGH)",
    "ENIGH # (INEGI, nueva serie)": "ENIGH # (INEGI, new series)",
    # SMN
    "Helada y lluvia fuerte en los próximos días": "Frost and heavy rain in the coming days", "Municipios productores con alerta": "Producing municipalities with an alert",
    "Alerta": "Alert", "Día": "Day", "lluvia fuerte": "heavy rain", "lluvia muy fuerte": "very heavy rain", "helada": "frost", "riesgo de helada": "frost risk",
    "de la producción con helada (# °C o menos)": "of production with frost (# °C or less)",
    "de la producción con riesgo de helada (# °C o menos)": "of production with frost risk (# °C or less)",
    "de la producción con lluvia muy fuerte (# mm o más en un día)": "of production with very heavy rain (# mm or more in a day)",
    "de la producción con lluvia fuerte (# mm o más en un día)": "of production with heavy rain (# mm or more in a day)",
    "#% con lluvia fuerte": "#% with heavy rain", "#% con riesgo de helada": "#% with frost risk", "#% de la producción con helada": "#% of production with frost",
    "Sin heladas ni lluvias fuertes en las zonas productoras": "No frost or heavy rain in producing areas",
    "Pronóstico por municipio del Servicio Meteorológico Nacional (CONAGUA) para los próximos # días: temperatura mínima y lluvia acumulada de cada día, cruzadas con la producción municipal del SIAP.":
        "Municipal forecast from the National Meteorological Service (CONAGUA) for the next # days: minimum temperature and accumulated rain for each day, crossed with SIAP municipal production.",
    "Parte de la producción = toneladas de los municipios con la alerta en algún día del pronóstico.": "Share of production = tonnes in municipalities with the alert on any day of the forecast.",
    "Clasificación de lluvias del SMN: fuertes de # a # mm, muy fuertes de # a # mm.": "SMN rain classification: heavy # to # mm, very heavy # to # mm.",
    "Generado el # @; vence en pocos días.": "Generated on # @; it expires within days.",
})
EXTRA[": kilos comprados por los hogares en la semana de referencia, por producto y estado, con el factor de expansión. Da un índice del consumo por persona de cada estado frente al nacional (con pocos hogares en la muestra se acerca a #) que reparte la demanda nacional entre estados sin cambiar el total. Mide lo que compran los hogares: no incluye restaurantes ni industria. Se puede apagar en el simulador."] = ": kilograms bought by households in the reference week, by product and state, with the expansion factor. It gives an index of each state's per-capita consumption versus the national one (with few households in the sample it moves toward #) that splits national demand among states without changing the total. It measures what households buy: it excludes restaurants and industry. It can be turned off in the simulator."
# Ronda 7 (revisión del idioma, 1 oct 2026): ficha de decisión, planeador, costos FIRA, siniestros, frescura, alertas,
# pronósticos en lenguaje llano y notas de la auditoría. Las claves ya van con los espacios reducidos (ver main).
EXTRA.update({
    '"Al día" = la fuente no ha publicado nada más reciente según su calendario habitual (incluido su retraso normal de publicación). Revisado el # @ #; los datos semanales se actualizan solos cada martes.':
        '"Up to date" = the source has published nothing newer according to its usual schedule (including its normal publication lag). Checked on # @ #; weekly data update automatically every Tuesday.',
    "# @": "# @", "# @ – # @": "# @ – # @", "# de @ de #": "# @ #", "@ de #": "@ #", "@:": "@:",
    "# mil t · MX #—": "# thousand t · MX #—",
    "# países con datos · @ total (mesa, vino y pasa).": "# countries with data · total @ (table, wine and raisin).",
    "# países con datos · Agrupa @ (#), @ (#) y otros berries (#): FAOSTAT registra en la # la mayor parte del comercio de berries.":
        "# countries with data · Groups @ (#), @ (#) and other berries (#): FAOSTAT records most berry trade under #.",
    "# señales en # productos. Umbrales: precio ±#% en dos semanas, ±#% contra hace un año; pronóstico ±#% en # semanas (solo si suele fallar menos de ±#%); embarques de @ ±#% contra hace un año. Detalle en cada producto.":
        "# signals in # products. Thresholds: price ±#% in two weeks, ±#% vs. a year ago; forecast ±#% in # weeks (only if it is usually off by less than ±#%); shipments from @ ±#% vs. a year ago. Details in each product.",
    # aranceles (respaldo: con el repintado en inglés salen de los campos *_en de data/acceso.js)
    "#% (@) (tasa básica, sin TLC)": "#% (@) (base rate, no FTA)", "#% (AAE @-@)": "#% (@-@ EPA)", "#% (NMF)": "#% (MFN)",
    "#% (NMF; sin preferencia para @)": "#% (MFN; no preference for @)", "#% (T-MEC)": "#% (USMCA)",
    "#% (T-MEC) + antidumping #% (orden AD desde #-@#)": "#% (USMCA) + antidumping #% (AD order since #-@#)",
    "#% (TLCUEM)": "#% (EU-Mexico FTA)", "#% (acuerdo RU-@)": "#% (UK-@ agreement)", "#% (tasa básica, sin TLC)": "#% (base rate, no FTA)",
    "#% (tasa provisional NMF; NMF #%)": "#% (provisional MFN rate; MFN #%)",
    "#% NMF con precio de entrada (al #-@#; estacional); sin preferencia para @": "#% MFN with entry price (as of #-@#; seasonal); no preference for @",
    "#% con precio de entrada (TLCUEM)": "#% with entry price (EU-Mexico FTA)",
    "#% dentro de cupo (TLCUEM); fuera de cupo #%": "#% in-quota (EU-Mexico FTA); out-of-quota #%",
    "· arancel": "· tariff", "Acceso a @:": "Access to @:",
    "#% o menos (mucha menos oferta)": "#% or less (much less supply)", "#% o más (mucha más oferta)": "#% or more (much more supply)",
    "$# millones": "$# million", "+$# millones": "+$# million",
    "(#% del promedio) ·": "(#% of average) ·", "(#% del promedio)": "(#% of average)",
    # balance: consumo oficial contra disponibilidad (cada frase en su propio nodo)
    "Con el consumo oficial, el modelo muestra un faltante que no se cubrió con importaciones: el mercado interno recibió menos producto.":
        "With official consumption, the model shows a shortfall not covered by imports: the domestic market received less product.",
    "Hay más producto disponible que el consumo oficial: excedente para merma, industria o inventario.":
        "More product is available than official consumption: surplus for waste, processing or inventory.",
    "Cambia la base en": "Change the baseline in",
    # relación precio–cosecha en palabras
    "($#). Cuando hay menos cosecha el precio tiende a subir, aunque no siempre (relación moderada).":
        "($#). When the harvest is smaller the price tends to rise, though not always (moderate relationship).",
    "($#). El precio no sigue a la cosecha nacional: pesan más las importaciones, el almacenamiento, la calidad o la exportación.":
        "($#). The price does not follow the national harvest: imports, storage, quality or exports weigh more.",
    "($#). El precio sigue claramente a la cosecha: sube cuando la producción nacional baja.":
        "($#). The price clearly follows the harvest: it rises when national production falls.",
    # estado por omisión
    "Las secciones por estado muestran": "The state sections show",
    ", el que más produce @. Toca tu estado en el mapa para verlas con el tuyo.": ", the top producer of @. Tap your state on the map to see them for yours.",
    "Es el estado que más produce @. Toca otro estado en el mapa para verlo.": "It is the top-producing state for @. Tap another state on the map to see it.",
    "@ importa una parte relevante de lo que consume en": "@ imports a relevant share of what it consumes in",
    # orígenes del USDA (ya en inglés)
    "Central America, Peru, South America, Brazil, @ And Peru": "Central America, Peru, South America, Brazil, @ And Peru",
    "Peru, @, Central America, @": "Peru, @, Central America, @",
    "col, @, chile, @, @, @, @, @, @, @, @, chile, @, @, @, berries": "cabbage, @, chili, @, @, @, @, @, @, @, @, chili, @, @, @, berries",
    "Cifras de FAOSTAT (hasta #) para comparar con otros países: pueden diferir del SIAP y de la estadística de comercio # que usa el resto del panel.":
        "FAOSTAT figures (up to #) to compare with other countries: they may differ from SIAP and from the # trade statistics used in the rest of the panel.",
    # ficha de decisión y planeador
    "Lo esencial para decidir · @": "Key facts to decide · @",
    "exportando por": "exporting through", "por": "via", "por @": "via @",
    "(precio en la frontera menos flete y antidumping; mediana del año)": "(border price minus freight and antidumping; annual median)",
    "(precio en la frontera menos flete; mediana del año)": "(border price minus freight; annual median)",
    "vendiendo en el mercado nacional: típico de # centrales de abasto (mayoreo menos #% de margen del mayorista y el flete); hasta $# en":
        "selling in the domestic market: typical of # wholesale markets (wholesale minus #% wholesaler margin and freight); up to $# in",
    "Mes a mes, en": "Month by month, in",
    "Planear la venta": "Plan the sale", "Planear la venta de @": "Plan the sale of @",
    "Exportar o vender en @, mes a mes, con el volumen que esperas": "Export or sell in @, month by month, with your expected volume",
    "Volumen a vender en el año (toneladas)": "Volume to sell in the year (tonnes)",
    "Margen del mayorista en la central": "Wholesaler margin at the market",
    "ingreso estimado vendiendo cada mes por el canal que más deja": "estimated revenue selling each month through the best-paying channel",
    "contra vender todo en el mercado nacional": "vs. selling everything in the domestic market",
    "Mes": "Month", "Exportar $/kg": "Export $/kg", "Nacional $/kg": "Domestic $/kg", "Conviene": "Best", "Ingreso": "Revenue",
    "Mercado nacional": "Domestic market",
    "El USDA no publica un precio en la frontera para @ con el que calcular el neto de exportar: la tabla solo compara centrales de abasto. Que no aparezca exportar no significa que no convenga.":
        "USDA does not publish a border price for @ to compute the export net: the table only compares wholesale markets. Exporting not showing up does not mean it is not worthwhile.",
    "El USDA no publica un precio en la frontera para @: no se puede calcular el neto de exportar.":
        "USDA does not publish a border price for @: the export net cannot be computed.",
    "Reparto del volumen: cosecha mensual del estado (avance del SIAP); los meses con menos de #% de su cosecha se omiten.":
        "Volume split: the state's monthly harvest (SIAP progress report); months with less than #% of its harvest are left out.",
    "Reparto del volumen: partes iguales (sin calendario de cosecha del estado).": "Volume split: equal parts (no state harvest calendar).",
    "Exportar: neto típico en la frontera (precio FOB del USDA × tipo de cambio, mediana de años anteriores) menos el flete al cruce y la cuota antidumping de #%.":
        "Export: typical net at the border (USDA FOB price × exchange rate, median of previous years) minus freight to the crossing and the #% antidumping duty.",
    "Exportar: neto típico en la frontera (precio FOB del USDA × tipo de cambio, mediana de años anteriores) menos el flete al cruce.":
        "Export: typical net at the border (USDA FOB price × exchange rate, median of previous years) minus freight to the crossing.",
    "Mercado nacional: precio frecuente del SNIIM en la central que más deja (mediana # × estacionalidad del mes, centrales con al menos # cotizaciones), menos #% de margen del mayorista (el SNIIM registra su precio de reventa) y el flete del estado a esa central.":
        "Domestic market: SNIIM most-frequent price at the best-paying wholesale market (# median × the month's seasonality, markets with at least # quotes), minus #% wholesaler margin (SNIIM records its resale price) and freight from the state to that market.",
    "Flete de # pesos por tonelada-km.": "Freight of # pesos per tonne-km.",
    "Es un techo para comparar canales: ambos precios incluyen empaque, comercialización y márgenes que no se descuentan, y no considera calidad, contratos ni acceso fitosanitario.":
        "It is a ceiling to compare channels: both prices include packing, marketing and margins that are not deducted, and it does not consider quality, contracts or phytosanitary access.",
    "Escenario: variación de producción en": "Scenario: production change in",
    # neto de exportación
    "Precio en la frontera $#/kg (US$# × #), menos #% de antidumping, menos flete de # km ($#/kg). Es":
        "Border price MX$#/kg (US$# × #), minus #% antidumping, minus # km of freight (MX$#/kg). That is",
    "Descuenta la cuota antidumping de @ de #% sobre el precio FOB, que paga el importador.":
        "Deducts the @ antidumping duty of #% on the FOB price, paid by the importer.",
    "Referencia: @, # lb cajas a granel (# kg).": "Reference: @, # lb loose cartons (# kg).",
    "Referencia: @, # lb cajas a granel. Flete con la tarifa del simulador (# pesos por tonelada-km). El precio FOB incluye empaque, enfriado, agente aduanal y margen del exportador, que no se descuentan aquí: es el techo de lo que podría llegarle al productor. Tipo de cambio: Reserva Federal (H.# DEXMXUS), promedio # Descuenta la cuota antidumping de @ de #% sobre el valor, que paga el importador.":
        "Reference: @, # lb loose cartons. Freight at the simulator rate (# pesos per tonne-km). The FOB price includes packing, cooling, customs broker and exporter margin, which are not deducted here: it is the ceiling of what could reach the producer. Exchange rate: Federal Reserve (H.# DEXMXUS), average # Deducts the @ antidumping duty of #% on the value, paid by the importer.",
    "Referencia: @, # lb cajas. Flete con la tarifa del simulador (# pesos por tonelada-km). El precio FOB incluye empaque, enfriado, agente aduanal y margen del exportador, que no se descuentan aquí: es el techo de lo que podría llegarle al productor. Tipo de cambio: Reserva Federal (H.# DEXMXUS), promedio #":
        "Reference: @, # lb cartons. Freight at the simulator rate (# pesos per tonne-km). The FOB price includes packing, cooling, customs broker and exporter margin, which are not deducted here: it is the ceiling of what could reach the producer. Exchange rate: Federal Reserve (H.# DEXMXUS), average #",
    "La mejor ciudad cada mes": "The best city each month",
    "Medianas mensuales # del mismo empaque en la frontera y en cada ciudad, con el flete de ese mes. Mayor diferencia del año: @ en @.":
        "Monthly # medians for the same pack at the border and in each city, with that month's freight. Largest gap of the year: @ in @.",
    "Diferencia": "Difference",
    # embarques y pronósticos
    "Embarques semanales que el USDA registra en los cruces con @ (reporte National Shipping Point Trends, # cwt = # t). No cubre todos los pasos: este año registró #% de lo que @ reporta exportar a @":
        "Weekly shipments USDA records at the crossings with @ (National Shipping Point Trends report, # cwt = # t). It does not cover every crossing: this year it recorded #% of what @ reports exporting to the @",
    "Embarques semanales que el USDA registra en los cruces con @ (reporte National Shipping Point Trends, # cwt = # t). No cubre todos los pasos: este año registró #% de lo que @ reporta exportar a @ (más de #%: la estadística mexicana subregistra parte de lo que cruza)":
        "Weekly shipments USDA records at the crossings with @ (National Shipping Point Trends report, # cwt = # t). It does not cover every crossing: this year it recorded #% of what @ reports exporting to the @ (over #%: Mexican statistics under-record part of what crosses)",
    "Hoy el precio está #% abajo de lo normal para estas fechas.": "Today the price is #% below normal for this time of year.",
    "Hoy el precio está #% arriba de lo normal para estas fechas.": "Today the price is #% above normal for this time of year.",
    "Hoy el precio está en su nivel normal para estas fechas.": "Today the price is at its normal level for this time of year.",
    "Pronóstico y rango probable (el precio real cayó ahí # de cada # veces)": "Forecast and likely range (the actual price fell there # out of # times)",
    # alertas
    "Movimientos de la semana · USDA al # @ · SNIIM al # @": "This week's moves · USDA as of # @ · SNIIM as of # @",
    "Precios y embarques que se movieron fuerte": "Prices and shipments that moved sharply",
    "Mucha menos oferta por venir": "Much less supply coming", "Mucha más oferta por venir": "Much more supply coming",
    "Mucha menos oferta por venir: superficie por cosechar #% contra el promedio #–#": "Much less supply coming: area left to harvest #% vs. the #–# average",
    "Mucha más oferta por venir: superficie por cosechar #% contra el promedio #–#": "Much more supply coming: area left to harvest #% vs. the #–# average",
    "SIAP, Avance de Siembras y Cosechas, situación al # de @ de # contra el promedio de los dos años anteriores al mismo corte (ciclos otoño-invierno y primavera-verano más perennes; riego y temporal). La superficie por cosechar (sembrada − cosechada − siniestrada) es lo que falta por salir al mercado en los próximos meses; lo ya cosechado a la fecha puede ir arriba aunque falte menos por cosechar (la cosecha se adelantó). Sin señal cuando la base es muy chica (menos de # ha por cosechar o # t). Mide oferta, no anticipa precios: en una prueba con #–# esta señal no anticipó el precio de mayoreo en @. No considera rendimientos, clima ni demanda. En el mapa, elige":
        "SIAP, Planting and Harvest Progress, status as of # @ # vs. the average of the two previous years at the same cutoff (fall-winter and spring-summer cycles plus perennials; irrigated and rain-fed). The area left to harvest (planted − harvested − lost) is what is still to reach the market in the coming months; what has been harvested to date may be higher even if less is left (the harvest came early). No signal when the base is very small (less than # ha to harvest or # t). It measures supply, it does not anticipate prices: in a #–# test this signal did not anticipate the wholesale price in @. It does not consider yields, weather or demand. On the map, choose",
    "Menos de #% de la producción con helada o lluvia fuerte (# municipios con alerta)": "Less than #% of production with frost or heavy rain (# municipalities with alerts)",
    "Menos de #% de la producción con helada o lluvia fuerte (# municipio con alerta)": "Less than #% of production with frost or heavy rain (# municipality with an alert)",
    # costos FIRA
    "Costo de producción contra precio al productor": "Production cost vs. farm-gate price",
    "El precio rural cubre el costo en # de # caso (estado y tipo de cultivo) con costo FIRA": "The farm-gate price covers the cost in # of # case (state and crop type) with a FIRA cost",
    "El precio rural cubre el costo en # de # casos (estado y tipo de cultivo) con costo FIRA": "The farm-gate price covers the cost in # of # cases (state and crop type) with a FIRA cost",
    "Costo $/kg": "Cost $/kg", "Precio rural $/kg": "Farm-gate $/kg", "Margen sobre el precio": "Margin over price", "Tipo": "Type",
    "cielo abierto": "open field", "protegida": "protected", "FIRA # · # t/ha": "FIRA # · # t/ha",
    "Costo: FIRA Agrocostos, costo paramétrico por hectárea entre el rendimiento esperado, del año más reciente con dato (#), llevado a pesos de ## con la inflación (OCDE/FRED hasta ##; después #% anual).":
        "Cost: FIRA Agrocostos, parametric cost per hectare divided by expected yield, from the latest year with data (#), brought to ## pesos with inflation (OECD/FRED through ##; then #% a year).",
    "Costo: FIRA Agrocostos, costo paramétrico por hectárea entre el rendimiento esperado, del año más reciente con dato (#–#), llevado a pesos de ## con la inflación (OCDE/FRED hasta ##; después #% anual).":
        "Cost: FIRA Agrocostos, parametric cost per hectare divided by expected yield, from the latest year with data (#–#), brought to ## pesos with inflation (OECD/FRED through ##; then #% a year).",
    "Precio: precio medio rural del SIAP # en el estado (todas las calidades y destinos).": "Price: SIAP # average farm-gate price in the state (all grades and destinations).",
    "FIRA advierte que son pocas observaciones y no representan al estado: sirven como orden de magnitud.":
        "FIRA warns these are few observations and do not represent the state: use them as an order of magnitude.",
    "La agricultura protegida (invernadero, malla) suele venderse más cara que el promedio rural, sobre todo para exportar: su margen aquí sale castigado.":
        "Protected agriculture (greenhouse, shade house) usually sells above the rural average, especially for export: its margin comes out penalized here.",
    "costo de producir $#/kg (FIRA # cielo abierto) contra $#/kg de precio rural (#%)": "production cost $#/kg (FIRA # open field) vs. $#/kg farm-gate price (#%)",
    "costo de producir $#/kg (FIRA # protegida) contra $#/kg de precio rural (#%)": "production cost $#/kg (FIRA # protected) vs. $#/kg farm-gate price (#%)",
    "costo de producir en el estado: $#/kg (FIRA #)": "production cost in the state: $#/kg (FIRA #)",
    # siniestros
    "Pérdidas por siniestro en diez años": "Crop losses over ten years", "Estados donde más se pierde": "States with the largest losses",
    "Pérdida promedio": "Average loss", "Peor año": "Worst year", "Sembrada (ha/año)": "Planted (ha/year)", "Parte": "Share",
    "Casi sin pérdidas registradas en #–#": "Almost no losses recorded in #–#",
    "Se pierde en promedio #% de lo sembrado · peor año # (#%)": "On average #% of the planted area is lost · worst year # (#%)",
    "pierde en promedio #% de lo sembrado (SIAP #–#)": "loses on average #% of the planted area (SIAP #–#)",
    "pérdida promedio en riego": "average loss, irrigated", "pérdida promedio en temporal": "average loss, rain-fed",
    "Superficie siniestrada entre superficie sembrada (SIAP, cierre municipal #–#): lo que se sembró y no llegó a cosecharse por un daño. El SIAP no publica la causa (helada, granizo, lluvia, sequía o plaga). En perennes casi no registra siniestros. Se excluyen # registros municipales que parecen errores de captura (siembran más de # veces lo normal y pierden casi todo). Estados con al menos # ha sembradas al año.":
        "Lost area divided by planted area (SIAP, municipal closing data #–#): what was planted and never harvested because of damage. SIAP does not publish the cause (frost, hail, rain, drought or pests). For perennials it records almost no losses. # municipal records that look like data-entry errors are excluded (they plant more than # times the usual and lose almost everything). States with at least # ha planted per year.",
    # resumen, simulador y fuentes
    "Producción entre consumo, antes de exportar. La producción alcanzaría para": "Production divided by consumption, before exports. Production would be enough for",
    "Produce #% del mundo (# mil t) y aporta #% de su exportación. Le sigue": "It produces #% of the world total (# thousand t) and supplies #% of its exports. Next is",
    "de cada $#": "out of every $#",
    "de cada $# que paga el consumidor llegan al productor, según el producto": "of every $# the consumer pays reaches the producer, depending on the product",
    "lo que queda en el país cubre #% del consumo de referencia": "what stays in the country covers #% of reference consumption",
    "lo que queda en el país cubre su consumo": "what stays in the country covers its consumption",
    "lo que queda en el país supera #% el consumo de referencia": "what stays in the country exceeds reference consumption by #%",
    "Incluye el tomate para industria (sobre todo en @), como la FAO.": "Includes processing tomato (mostly in @), like FAO.",
    "Toda la @ (fresca, industria y semilla); Statistics Canada no separa el destino en la producción.":
        "All @ (fresh, processing and seed); Statistics Canada does not split production by use.",
    "Ojo: @, @ y otros centros logísticos compran para reexportar a toda Europa. Es un punto de partida: los países con acceso cerrado para el producto mexicano van al final; el arancel y los requisitos están en la columna Acceso. Elige":
        "Note: @, @ and other logistics hubs buy to re-export across Europe. It is a starting point: countries with closed access for the Mexican product go last; the tariff and requirements are in the Access column. Choose",
    "al año (el ahorro en márgenes se aplica a todo el consumo nacional; el de transporte, solo a las # Mt que se mueven entre estados). El productor mantiene su precio; parte del ahorro podría destinarse a pagarle mejor.":
        "per year (the margin savings apply to all national consumption; the transport savings only to the # Mt moved between states). The producer keeps their price; part of the savings could go to paying them better.",
    "al año (el ahorro en márgenes se aplica a todo el consumo nacional; el de transporte, solo a las # mil t que se mueven entre estados). El productor mantiene su precio; parte del ahorro podría destinarse a pagarle mejor.":
        "per year (the margin savings apply to all national consumption; the transport savings only to the # thousand t moved between states). The producer keeps their price; part of the savings could go to paying them better.",
    "del año analizado ((producción − exportación + importación) ÷ población). Cuando difieren más de #%, el balance lo señala: en la mayoría de las @ coinciden de cerca (@ y @ quedan por arriba del consumo oficial); en @, chile y @ la producción # cayó frente a # sin que bajaran las exportaciones.":
        "of the analyzed year ((production − exports + imports) ÷ population). When they differ by more than #%, the balance flags it: for most @ they match closely (@ and @ are above official consumption); in @, chili and @ production in # fell versus # without exports falling.",
    "la producción por entidad y el precio medio rural provienen del SIAP (cierre agrícola municipal). Exportación, importación y países provienen de la estadística oficial de comercio exterior (INEGI/SE vía UN Comtrade). Los precios de mayoreo son del SNIIM y los precios al consumidor de PROFECO. El consumo per cápita es el del Panorama Agroalimentario del SIAP y la población, la proyección CONAPO del año analizado. Todas las cifras en uso provienen de fuentes oficiales.":
        "production by state and the average farm-gate price come from SIAP (municipal agricultural closing data). Exports, imports and countries come from official foreign trade statistics (INEGI/SE via UN Comtrade). Wholesale prices are from SNIIM and consumer prices from PROFECO. Per-capita consumption is from the SIAP Agri-Food Panorama and population is the CONAPO projection for the analyzed year. All figures in use come from official sources.",
})
# Referencia del USDA con el empaque en su propio nodo (en inglés se deja como lo publica el USDA)
_REF_FOB = (". Flete con la tarifa del simulador (# pesos por tonelada-km). El precio FOB incluye empaque, enfriado, agente aduanal y margen del exportador, que no se descuentan aquí: es el techo de lo que podría llegarle al productor. Tipo de cambio: Reserva Federal (H.# DEXMXUS), promedio #",
            ". Freight at the simulator rate (# pesos per tonne-km). The FOB price includes packing, cooling, customs broker and exporter margin, which are not deducted here: it is the ceiling of what could reach the producer. Exchange rate: Federal Reserve (H.# DEXMXUS), average #")
EXTRA.update({
    "Referencia: @,": "Reference: @,", "@,": "@,", "(# kg); en la frontera, @,": "(# kg); at the border, @,",
    _REF_FOB[0]: _REF_FOB[1],
    _REF_FOB[0] + " Descuenta la cuota antidumping de @ de #% sobre el valor, que paga el importador.":
        _REF_FOB[1] + " Deducts the @ antidumping duty of #% on the value, paid by the importer.",
    "· # cotizaciones": "· # quotes",
})
EXTRA.update({
    "la disponibilidad # quedó por debajo del consumo oficial (datos #; hasta #% menos): la cosecha bajó y la exportación se mantuvo.":
        "# availability fell below official consumption (# data; up to #% less): the harvest dropped while exports held steady.",
    "Consumo: Panorama SIAP # (datos #)": "Consumption: SIAP Panorama # (# data)",
    "Consumo: Panorama SIAP # (datos #) · Población: CONAPO #": "Consumption: SIAP Panorama # (# data) · Population: CONAPO #",
    "Hay edición nueva": "New edition out",
    "exporta # mil t, #% a @: más de lo que el SIAP registra como producción": "exports # thousand t, #% to the @: more than SIAP records as production",
    "exporta # mil t: más de lo que el SIAP registra como producción": "exports # thousand t: more than SIAP records as production",
    "exporta # Mt, #% a @: más de lo que el SIAP registra como producción": "exports # Mt, #% to the @: more than SIAP records as production",
    "Para exportar # mil t y cubrir el consumo nacional (# mil t) se necesitan al menos": "Exporting # thousand t and covering national consumption (# thousand t) requires at least",
    "Para exportar # mil t y cubrir el consumo nacional (# t) se necesitan al menos": "Exporting # thousand t and covering national consumption (# t) requires at least",
    ", #% más de lo que registra el SIAP; FAOSTAT # estima # mil t. Lo más probable es que la producción real esté más cerca de esa cifra.":
        ", #% more than SIAP records; FAOSTAT # estimates # thousand t. Actual production is most likely closer to that figure.",
    ", #% más de lo que registra el SIAP. Lo más probable es que la producción real esté más cerca de esa cifra.":
        ", #% more than SIAP records. Actual production is most likely closer to that figure.",
})
EXTRA.update({
    "Referencia:": "Reference:", "(# kg); en la frontera,": "(# kg); at the border,",
    "Precio en ese cruce $#/kg (US$# × #) menos flete de # km ($#/kg). Es": "Price at that crossing MX$#/kg (US$# × #) minus # km of freight (MX$#/kg). That is",
    "Precio en ese cruce $#/kg (US$# × #), menos #% de antidumping, menos flete de # km ($#/kg). Es":
        "Price at that crossing MX$#/kg (US$# × #), minus #% antidumping, minus # km of freight (MX$#/kg). That is",
    "@ aporta #% de los embarques que registra el USDA en @": "@ supplies #% of the shipments USDA records in the @",
    "Más alto: @, US$# el kg · @ en la frontera (promedio de los cruces), US$#": "Highest: @, US$# per kg · @ at the border (average of all crossings), US$#",
    "Productor en @, US$# el kg · @ en la frontera (promedio de los cruces), US$#": "Grower in @, US$# per kg · @ at the border (average of all crossings), US$#",
    "Mediana # del precio en empacadora (lo que recibe el productor al empacar), semanal, todas las variedades sin orgánicos (en @ incluye cherry); # US$ por euro (Reserva Federal). @ en la frontera con @ (promedio de todos los cruces): US$#/kg (USDA, FOB). No incluye flete a Europa, aranceles ni certificaciones.":
        "# median packing-house price (what the grower receives at packing), weekly, all varieties excluding organic (for @ it includes cherry); # US$ per euro (Federal Reserve). @ at the border with the @ (average of all crossings): US$#/kg (USDA, FOB). Excludes freight to Europe, tariffs and certifications.",
})
_LISTA0 = {1: ("@", "@"), 2: ("@ y @", "@ and @")}
for _n, (_es, _en) in _LISTA0.items():
    EXTRA[f"Mejores precios con producto mexicano: {_es} · @ aporta #% de los embarques que registra el USDA en @"] = (
        f"Best prices with Mexican product: {_en} · @ supplies #% of the shipments USDA records in the @")
EXTRA["US$/kg. Flete = tarifa mediana # por camión refrigerado del cruce a la ciudad (USDA National Truck Rate Report) ÷ # kg por carga (# lb). Se elige el cruce que deja el producto más barato en cada ciudad. La diferencia cubre descarga, merma, financiamiento y el margen del importador y del mayorista. Referencia:"] = (
    "US$/kg. Freight = # median rate per refrigerated truck from the crossing to the city (USDA National Truck Rate Report) ÷ # kg per load (# lb). The crossing that lands the product cheapest in each city is chosen. The difference covers unloading, shrink, financing and the importer's and wholesaler's margins. Reference:")
EXTRA.update({
    "Comercio: USDA # (cruces registrados; sin fracción arancelaria propia)": "Trade: USDA # (recorded crossings; no tariff line of its own)",
    "Exportación oficial": "Official exports", "Exportación (preliminar)": "Exports (preliminary)",
    "Fracciones arancelarias (SA):": "Tariff lines (HS):",
    "Estimación, no registro: el USDA reporta el cruce, no el estado de origen. Se reparte lo que cruzó cada semana entre los estados con excedente (cosecha del mes según el avance mensual del SIAP # menos su consumo) según su cercanía a cada cruce. Principal ruta de @:":
        "An estimate, not a record: USDA reports the crossing, not the state of origin. What crossed each week is split among states with a surplus (the month's harvest from the SIAP # monthly progress report minus their consumption) by proximity to each crossing. Main route for @:",
    "Estimación, no registro: el USDA reporta el cruce, no el estado de origen. Se reparte lo que cruzó cada semana entre los estados con excedente (producción SIAP # menos su consumo) según su cercanía a cada cruce. Principal ruta de @:":
        "An estimate, not a record: USDA reports the crossing, not the state of origin. What crossed each week is split among states with a surplus (SIAP # production minus their consumption) by proximity to each crossing. Main route for @:",
    "Mucha menos oferta por venir: producción a la fecha #% contra el promedio #–#": "Much less supply coming: production to date #% vs. the #–# average",
    "Mucha más oferta por venir: producción a la fecha #% contra el promedio #–#": "Much more supply coming: production to date #% vs. the #–# average",
    "Superficie por cosechar: # ha, — contra el promedio #–# al mismo corte.": "Area left to harvest: # ha, — vs. the #–# average at the same cutoff.",
    "pierde en promedio <#% de lo sembrado (SIAP #–#)": "loses on average <#% of the planted area (SIAP #–#)",
    "Se pierde en promedio <#% de lo sembrado · peor año # (#%)": "On average <#% of the planted area is lost · worst year # (#%)",
})
# notas de precios no comparables (js/paleta.js, precioNoComparable)
for _pre_es, _pre_en in (("No se calcula cuánto llega al productor: ", "The share reaching the producer is not computed: "),
                         ("Esta cadena compara precios de productos distintos: ", "This chain compares prices of different products: ")):
    for _n_es, _n_en in (
            ("El mayoreo (SNIIM) y el consumidor (PROFECO) son de @ D'Anjou, casi toda importada; el precio rural es de @ criolla nacional.",
             "Wholesale (SNIIM) and consumer (PROFECO) prices are for D'Anjou @, almost all imported; the farm-gate price is for domestic native @."),
            ("El mayoreo y el consumidor son de @ amarillo de primera; el precio rural mezcla criollo y @ para industria.",
             "Wholesale and consumer prices are for top-grade yellow @; the farm-gate price mixes native and processing @."),
            ("El precio al consumidor es de @ pelada en mitades; el rural y el de mayoreo son de @ con cáscara.",
             "The consumer price is for shelled @ halves; the farm-gate and wholesale prices are for in-shell @."),
            ("El precio al consumidor es de tortilla de @: de # kg de grano salen cerca de # kg de tortilla, con molienda, gas y mano de obra de por medio.",
             "The consumer price is for @ tortillas: # kg of grain yields about # kg of tortillas, with milling, gas and labor in between."),
            ("El precio al consumidor es de harina de @ empacada; el rural es de grano.",
             "The consumer price is for packaged @ flour; the farm-gate price is for grain."),
            ("El precio rural es de @ palay (con cáscara); el mayoreo y el consumidor son de @ pulido: de # kg de palay salen cerca de # kg de pulido.",
             "The farm-gate price is for paddy @; wholesale and consumer prices are for milled @: # kg of paddy yields about # kg of milled rice.")):
        EXTRA[_pre_es + _n_es] = _pre_en + _n_en
for _sep_es, _sep_en in ((", ", ", "), (" y ", " and ")):
    for _n in (2, 3, 4):
        _es = _sep_es.join(["@"] * _n) if _sep_es == ", " else ", ".join(["@"] * (_n - 1)) + " y @"
        _en = ", ".join(["@"] * _n) if _sep_es == ", " else ", ".join(["@"] * (_n - 1)) + " and @"
        EXTRA[f"No entran al total nacional {_es}: en algún año su avance registra más cosecha o superficie de la que el estado produce en todo el año (probable error de captura del SIAP)."] = (
            f"Not included in the national total: {_en}. In some year their progress report records more harvest or area than the state produces in a whole year (probable SIAP data-entry error).")
# Canadá: mayoreo en Toronto y Montreal (js/precios_canada.js)
_CA_NOTA_ES = ", sin orgánicos; por kg según el peso del empaque{caja}. La gráfica usa todos los años desde # Dólares canadienses a US$ con # por dólar (Reserva Federal (H.# DEXCAUS), promedio de # meses). El flete estimado usa la tarifa por km de los camiones refrigerados del USDA desde la frontera a las ciudades del este de @; no incluye el cruce a @. Como en @, es el precio de reventa: incluye flete, merma y el margen del importador y del mayorista."
_CA_NOTA_EN = ", excluding organic; per kg from the package weight{caja}. The chart uses every year since # Canadian dollars to US$ at # per dollar (Federal Reserve (H.# DEXCAUS), # month average). The estimated freight uses the per-km rate of USDA refrigerated trucks from the border to eastern @ cities; it excludes crossing into @. As in the @, it is the resale price: it includes freight, shrink and the importer's and wholesaler's margins."
EXTRA.update({
    _CA_NOTA_ES.format(caja=""): _CA_NOTA_EN.format(caja=""),
    _CA_NOTA_ES.format(caja=" (InfoHort no publica el peso de la caja: se supone la caja estándar de # lb, así que el precio por kg es aproximado y no se compara con @)"):
        _CA_NOTA_EN.format(caja=" (InfoHort does not publish the carton weight: the standard # lb carton is assumed, so the per-kg price is approximate and is not compared with the @)"),
    _CA_NOTA_ES.format(caja="").replace("del empaque. La gráfica", "del empaque. La variedad no es la misma que la referencia del USDA, así que no se compara con @ La gráfica"):
        _CA_NOTA_EN.format(caja="").replace("package weight. The chart", "package weight. The variety is not the USDA reference, so it is not compared with the @ The chart"),
    "En @ (mayoreo de Toronto y Montreal) el producto mexicano se vende en US$#/kg (aproximado); el flete estimado a Toronto es de US$#/kg.":
        "In @ (Toronto and Montreal wholesale) Mexican product sells for US$#/kg (approximate); estimated freight to Toronto is US$#/kg.",
    "Precio que piden los mayoristas de Toronto y Montreal a las tiendas (InfoHort, Agriculture and Agri-Food Canada), del # de @ de # al # de @ de #;":
        "Asking price from Toronto and Montreal wholesalers to retailers (InfoHort, Agriculture and Agri-Food Canada), from # @ # to # @ #;",
    "@: mayoreo en Toronto y Montreal": "@: wholesale in Toronto and Montreal", "InfoHort #": "InfoHort #",
    "@ US$#/kg, #% de las cotizaciones · #% frente a @": "@ US$#/kg, #% of quotes · #% vs. the @",
    "@ US$#/kg, #% de las cotizaciones": "@ US$#/kg, #% of quotes",
    "producto mexicano ($# pesos), mediana del último año; #% de las cotizaciones son de @": "Mexican product (MX$#), median of the last year; #% of quotes are from @",
    "producto mexicano, mediana del último año; #% de las cotizaciones son de @": "Mexican product, median of the last year; #% of quotes are from @",
    "frente al mayoreo del producto mexicano en @ (US$#/kg, USDA)": "vs. Mexican product wholesale in the @ (US$#/kg, USDA)",
    "Solo @": "Only @", "no hubo cotizaciones de otros orígenes en el último año": "no quotes from other origins in the last year",
    "Sin @": "No @", "en el último año no hubo cotizaciones de origen @; lo abastecen @ y @": "no quotes of @ origin in the last year; supplied by @ and @",
    "en el último año no hubo cotizaciones de origen @; lo abastecen @": "no quotes of @ origin in the last year; supplied by @",
    "Sin producto mexicano en el último año · @ #% de las cotizaciones": "No Mexican product in the last year · @ #% of quotes",
    "Mejores meses con producto mexicano: @ y @.": "Best months with Mexican product: @ and @.", "Mejores meses con producto mexicano: @.": "Best months with Mexican product: @.",
    "Precio por mes en Toronto y Montreal (US$/kg)": "Price by month in Toronto and Montreal (US$/kg)",
    "@: #% de las cotizaciones son de @": "@: #% of quotes are from @",
    "Origen @": "@ origin", "Otros orígenes": "Other origins", "Parte de @ en las cotizaciones": "@ share of quotes",
    "@ US$/kg": "@ US$/kg", "Todos US$/kg": "All US$/kg", "Parte de @": "@ share", "Flete estimado": "Estimated freight", "desde": "from",
    "Campo más invernadero. La cifra de campo incluye el @ para industria (sobre todo en @).": "Field plus greenhouse. The field figure includes processing @ (mostly in @).",
    "En @ (mayoreo de Toronto y Montreal) el producto mexicano se vende en US$#/kg, #% frente al mayoreo en @; el flete estimado a Toronto es de US$#/kg.":
        "In @ (Toronto and Montreal wholesale) Mexican product sells for US$#/kg, #% vs. wholesale in the @; estimated freight to Toronto is US$#/kg.",
    "En @ (mayoreo de Toronto y Montreal) el producto mexicano se vende en US$#/kg; el flete estimado a Toronto es de US$#/kg.":
        "In @ (Toronto and Montreal wholesale) Mexican product sells for US$#/kg; estimated freight to Toronto is US$#/kg.",
    "InfoHort (@): mayoreo en Toronto y Montreal": "InfoHort (@): wholesale in Toronto and Montreal",
    "al # de @": "as of # @",
})
for _n in (1, 2, 3):
    for _tipo_es, _tipo_en in (("otros orígenes", "other origins"), ("todos los orígenes", "all origins")):
        EXTRA[f"{_tipo_es}: " + ", ".join(["@ #%"] * _n) + " de las cotizaciones"] = f"{_tipo_en}: " + ", ".join(["@ #%"] * _n) + " of quotes"
# Oferta, demanda y rutas en el mundo (js/oferta_global.js)
EXTRA.update({
    "y # más.": "and # more.",
    "Oferta, demanda y rutas en el mundo": "Supply, demand and trade routes worldwide",
    "Quién produce de más, a quién le falta y qué rutas se podrían acortar": "Who produces a surplus, who falls short and which routes could be shortened",
    "del consumo mundial cruza una frontera (# Mt de # Mt)": "of world consumption crosses a border (# Mt of # Mt)",
    "del consumo mundial cruza una frontera (# mil t de # Mt)": "of world consumption crosses a border (# thousand t of # Mt)",
    "del comercio es de ida y vuelta: países que importan lo mismo que exportan (temporadas, reexportación o variedades)":
        "of trade goes both ways: countries importing what they also export (seasons, re-exports or varieties)",
    "menos toneladas-kilómetro si cada país con faltante se abasteciera de los excedentes más cercanos (límite teórico)":
        "fewer tonne-kilometres if each short country sourced from the nearest surpluses (theoretical limit)",
    "Producen más de lo que consumen": "Produce more than they consume", "Excedente": "Surplus", "Sobre su consumo": "Over its consumption",
    "#× su consumo": "#× its consumption", "casi todo se exporta": "almost all exported",
    "No cubren su consumo": "Do not cover their consumption", "Faltante": "Shortfall", "De su consumo": "Of its consumption",
    "# países con excedente y # con faltante. Consumo aparente = producción − exportación + importación (FAOSTAT #); incluye mermas y usos industriales.":
        "# countries with a surplus and # with a shortfall. Apparent consumption = production − exports + imports (FAOSTAT #); includes losses and industrial uses.",
    "Dónde se podrían acortar las rutas": "Where routes could be shortened", "Compra": "Buyer", "Hoy le venden": "Supplied today by",
    "Más cerca": "Nearer supply", "Distancia": "Distance", "Toneladas": "Tonnes", "Destino": "Destination", "Origen": "Origin",
    "@ #%, @ #%": "@ #%, @ #%", "@ #%": "@ #%",
    "ninguno: también exporta (reexportación o temporada)": "none: it also exports (re-export or season)",
    "Rutas: matriz de comercio de FAOSTAT # (lo que reporta el importador o, si falta, el exportador), distancia en línea recta entre países. Hoy cada tonelada recorre en promedio # km. El límite teórico resuelve un problema de transporte: abastece la importación neta de cada país con la exportación neta de los demás al menor número de toneladas-kilómetro (# contra # millones). Con datos anuales no ve temporadas (un país importa en su contraestación lo que exporta en su cosecha), variedades, calidad, contratos, precios ni acceso fitosanitario: indica dónde hay rutas largas que vale la pena revisar, no un plan.":
        "Routes: FAOSTAT # trade matrix (as reported by the importer or, if missing, the exporter), straight-line distance between countries. Today each tonne travels # km on average. The theoretical limit solves a transportation problem: it supplies each country's net imports with the others' net exports at the fewest tonne-kilometres (# vs. # million). With annual data it does not see seasons (a country imports in its off-season what it exports at harvest), varieties, quality, contracts, prices or phytosanitary access: it points to long routes worth reviewing, not a plan.",
    "Faltante # mil t": "Shortfall # thousand t", "Faltante # Mt": "Shortfall # Mt", "Faltante # t": "Shortfall # t",
    "Excedente # mil t": "Surplus # thousand t", "Excedente # Mt": "Surplus # Mt", "Excedente # t": "Surplus # t",
    "@ importa más de lo que exporta": "@ imports more than it exports", "@ exporta más de lo que importa": "@ exports more than it imports",
    "@ importa más de lo que exporta (#% de su consumo)": "@ imports more than it exports (#% of its consumption)",
    "@ exporta más de lo que importa (#% de su consumo)": "@ exports more than it imports (#% of its consumption)",
    "importa, a # km en promedio": "imported, # km away on average", "importa": "imported", "exporta": "exported",
    "De dónde importa @": "Where @ imports from", "A dónde vende @": "Where @ sells",
    "Como @ tiene excedente, en el límite teórico no importaría: lo que compra es de temporada, de otra variedad o para reexportar.":
        "Since @ has a surplus, in the theoretical limit it would not import: what it buys is seasonal, another variety or for re-export.",
    "FAOSTAT # matriz de comercio por país de origen y destino; las cifras de comercio pueden diferir de las de INEGI que usa el resto del panel.":
        "FAOSTAT # trade matrix by country of origin and destination; trade figures may differ from the INEGI figures used in the rest of the panel.",
    "FAOSTAT # matriz de comercio por país de origen y destino; las cifras de comercio pueden diferir de las de INEGI que usa el resto del panel. Detalle mundial en la vista @, pestaña Producto.":
        "FAOSTAT # trade matrix by country of origin and destination; trade figures may differ from the INEGI figures used in the rest of the panel. Worldwide detail in the @ view, Product tab.",
    "@ en la oferta mundial": "@ in world supply", "De dónde importa, a dónde vende y qué rutas serían más cortas": "Where it imports from, where it sells and which routes would be shorter",
    "Cargando el análisis mundial…": "Loading the worldwide analysis…", "# km en promedio": "# km on average",
})
for _n in range(1, 6):
    EXTRA["En el reparto de menor distancia para todo el mundo, el faltante de @ vendría de " + ", ".join(["@ (# km)"] * _n) + ": los excedentes más cercanos ya cubren a otros países con menos distancia."] = (
        "In the shortest-distance allocation for the whole world, @'s shortfall would come from " + ", ".join(["@ (# km)"] * _n) + ": the nearest surpluses already cover other countries at shorter distances.")
    EXTRA["En el reparto de menor distancia, el excedente de @ iría a " + ", ".join(["@ (#%)"] * _n) + "."] = (
        "In the shortest-distance allocation, @'s surplus would go to " + ", ".join(["@ (#%)"] * _n) + ".")
EXTRA.update({
    "# países con datos · La partida FAO # agrupa @, @ y mangostán.": "# countries with data · FAO item # groups @, @ and mangosteen.",
    "# países con datos · La partida FAO # agrupa @ y nabo.": "# countries with data · FAO item # groups @ and turnip.",
    "Produce #% del mundo (# t) y aporta #% de su exportación. El líder es": "It produces #% of the world total (# t) and supplies #% of its exports. The leader is",
    "Produce #% del mundo (# t) y aporta #% de su exportación. Le sigue": "It produces #% of the world total (# t) and supplies #% of its exports. Next is",
    "Produce #% del mundo (# mil t) y aporta #% de su exportación. El líder es": "It produces #% of the world total (# thousand t) and supplies #% of its exports. The leader is",
    "Produce #% del mundo (# Mt) y aporta #% de su exportación. El líder es": "It produces #% of the world total (# Mt) and supplies #% of its exports. The leader is",
    "Produce #% del mundo (# Mt) y aporta #% de su exportación. Le sigue": "It produces #% of the world total (# Mt) and supplies #% of its exports. Next is",
    "@: — · #% del mundo": "@: — · #% of the world",
})
# Granos y leguminosas (js/granos.js, notas de data/productos.js, precios, fuentes)
_PG_INT = " (Banco Mundial, Commodity Price Data (Pink Sheet), mensual; tipo de cambio: Reserva Federal (DEXMXUS)), convertido con el tipo de cambio de cada mes; no incluye flete, aranceles ni manejo hasta @."
_PG_INT_EN = " (World Bank, Commodity Price Data (Pink Sheet), monthly; exchange rate: Federal Reserve (DEXMXUS)), converted at each month's exchange rate; excludes freight, tariffs and handling to @."
_BAL = "SIAP, análisis de balanzas disponibilidad-consumo (reporte de @ # publicado el # de @ de #); ciclo comercial de @ # a @ #"
_BAL_EN = "SIAP, availability–consumption balance analysis (report for @ # published # @ #); marketing year from @ # to @ #"
EXTRA.update({
    "Balanza oficial: oferta y demanda": "Official balance: supply and demand",
    "Ciclo #/#: importación # mil t, #% del consumo": "Marketing year #/#: imports # thousand t, #% of consumption",
    "Ciclo #/#: importación # Mt, #% del consumo": "Marketing year #/#: imports # Mt, #% of consumption",
    "del consumo se cubre con importación (ciclo #/#; con meses estimados)": "of consumption is covered by imports (#/# marketing year; with estimated months)",
    "del consumo se cubre con importación (ciclo #/#)": "of consumption is covered by imports (#/# marketing year)",
    "inventario al cierre del ciclo ≈ # meses de consumo (#% contra #/#)": "ending stocks ≈ # months of consumption (#% vs. #/#)",
    "inventario al cierre del ciclo ≈ # meses de consumo": "ending stocks ≈ # months of consumption",
    "Miles de toneladas": "Thousand tonnes", "Cambio": "Change", "Inventario inicial": "Beginning stocks", "Oferta total": "Total supply",
    "Consumo humano": "Food use", "Consumo pecuario": "Feed use", "Mermas": "Losses", "Demanda total": "Total demand", "Consumo": "Consumption",
    "Oferta por mes del ciclo #/# (miles de t)": "Supply by month, #/# marketing year (thousand t)", "Meses estimados": "Estimated months",
    _BAL + " Inventario al cierre = oferta − demanda.": _BAL_EN + " Ending stocks = supply − demand.",
    _BAL + " Suma del @ panificable y el cristalino. Inventario al cierre = oferta − demanda.": _BAL_EN + " Sum of bread and durum @. Ending stocks = supply − demand.",
    _BAL + " Convertido a @ palay (pulido ÷ #) para compararlo con la producción del mapa. Inventario al cierre = oferta − demanda.":
        _BAL_EN + " Converted to paddy @ (milled ÷ #) to compare with the map's production. Ending stocks = supply − demand.",
    "@ y el mundo, con proyección": "@ and the world, with projection",
    "#/#: @ #º importador del mundo · inventario mundial #% del consumo": "#/#: @ is the world's No. # importer · world stocks #% of consumption",
    "importador del mundo en #/# (proyección del USDA); el USDA no separa blanco y amarillo": "importer in the world in #/# (USDA projection); USDA does not split white and yellow",
    "importador del mundo en #/# (proyección del USDA)": "importer in the world in #/# (USDA projection)",
    "del consumo de @ importado en #/# (# Mt de # Mt)": "of @'s consumption imported in #/# (# Mt of # Mt)",
    "del consumo de @ importado en #/# (# mil t de # Mt)": "of @'s consumption imported in #/# (# thousand t of # Mt)",
    "del consumo de @ importado en #/# (# mil t de # mil t)": "of @'s consumption imported in #/# (# thousand t of # thousand t)",
    "inventario mundial entre consumo al cierre de #/# (# pts contra #/#): más alto, más holgura y precios más bajos":
        "world stocks-to-use at the end of #/# (# pts vs. #/#): higher means more slack and lower prices",
    "@ por ciclo comercial (el último es proyección)": "@ by marketing year (the last one is a projection)",
    "USDA FAS, Production, Supply and Distribution (PSD), con la proyección del último informe WASDE; años comerciales del USDA. Puede diferir de la balanza del SIAP (otro calendario y otras fuentes).":
        "USDA FAS, Production, Supply and Distribution (PSD), with the latest WASDE projection; USDA marketing years. It may differ from SIAP's balance (other calendar and sources).",
    "USDA FAS, Production, Supply and Distribution (PSD), con la proyección del último informe WASDE; años comerciales del USDA, @ pulido. Puede diferir de la balanza del SIAP (otro calendario y otras fuentes).":
        "USDA FAS, Production, Supply and Distribution (PSD), with the latest WASDE projection; USDA marketing years, milled @. It may differ from SIAP's balance (other calendar and sources).",
    "Precio internacional contra el nacional": "International vs. domestic price", "Banco Mundial": "World Bank",
    "Internacional US$#/t en @ #": "International US$#/t in @ #",
    "precio internacional en @ # ($# pesos por kg), #% contra hace un año": "international price in @ # (MX$# per kg), #% vs. a year ago",
    "mayoreo nacional (SNIIM # mediana de # centrales)": "domestic wholesale (SNIIM # median of # markets)",
    "precio al productor (SIAP)": "farm-gate price (SIAP)", "@ #": "@ #",
    "Internacional (pesos/kg)": "International (MXN/kg)", "Mayoreo SNIIM": "SNIIM wholesale", "Productor SIAP": "SIAP farm-gate",
    "Internacional: @ @ No. # FOB Golfo" + _PG_INT: "International: @, @ No. # FOB Gulf" + _PG_INT_EN,
    "Internacional: @ @ No. # FOB Golfo" + _PG_INT + " Sin precio internacional vigente de @ (el Banco Mundial lo dejó de publicar en #): se muestra el del @, al que suele seguir de cerca.":
        "International: @, @ No. # FOB Gulf" + _PG_INT_EN + " No current international @ price (the World Bank stopped publishing it in #): @ is shown, which it usually tracks closely.",
    "Internacional: @ rojo duro de invierno (HRW) @, FOB Golfo" + _PG_INT: "International: hard red winter (HRW) @ @, FOB Gulf" + _PG_INT_EN,
    "Internacional: @ blanco tailandés #% quebrado, FOB Bangkok" + _PG_INT + " Es precio de @ blanco; el mayoreo del SNIIM es @ pulido y el del productor, palay (más barato por kg).":
        "International: Thai white @ #% broken, FOB Bangkok" + _PG_INT_EN + " It is a white @ price; SNIIM wholesale is milled @ and the farm-gate price is paddy (cheaper per kg).",
    "Internacional: @, CIF Rotterdam" + _PG_INT: "International: @, CIF Rotterdam" + _PG_INT_EN,
    "Internacional: @ (FMI)" + _PG_INT: "International: @ (IMF)" + _PG_INT_EN,
    "Cifras de FAOSTAT (hasta #) para comparar con otros países: pueden diferir del SIAP y de la estadística de comercio # que usa el resto del panel. @, blanco y amarillo juntos (FAOSTAT no los separa).":
        "FAOSTAT figures (up to #) to compare with other countries: they may differ from SIAP and from the # trade statistics used in the rest of the panel. @, white and yellow together (FAOSTAT does not split them).",
    "Importación: de dónde llega": "Imports: where they come from", "FAOSTAT · USDA": "FAOSTAT · USDA",
    "De dónde llega lo que importa @": "Where @'s imports come from", "Quién importa en el mundo (#/#)": "Who imports in the world (#/#)",
    "FAOSTAT # matriz de comercio · volumen: SIAP, balanza disponibilidad-consumo #/#": "FAOSTAT # trade matrix · volume: SIAP, availability–consumption balance #/#",
    "FAOSTAT # matriz de comercio · volumen: Comtrade/INEGI #": "FAOSTAT # trade matrix · volume: Comtrade/INEGI #",
    "FAOSTAT # matriz de comercio · volumen: importación: FAOSTAT # (espejo); exportación: Comtrade/INEGI #":
        "FAOSTAT # trade matrix · volume: imports: FAOSTAT # (mirror); exports: Comtrade/INEGI #",
    "Comercio: SIAP, balanza disponibilidad-consumo #/#": "Trade: SIAP, availability–consumption balance #/#",
    "Comercio: importación: FAOSTAT # (espejo); exportación: Comtrade/INEGI #": "Trade: imports: FAOSTAT # (mirror); exports: Comtrade/INEGI #",
    "Comercio: Comtrade/INEGI #": "Trade: Comtrade/INEGI #",
    "Lo que @ reporta a Naciones Unidas (Comtrade) es menor: # mil t importadas. Se usa la balanza del SIAP o lo que reportan los países exportadores.":
        "What @ reports to the United Nations (Comtrade) is lower: # thousand t imported. SIAP's balance or what exporting countries report is used.",
    "Lo que @ reporta a Naciones Unidas (Comtrade) es menor: # Mt importadas. Se usa la balanza del SIAP o lo que reportan los países exportadores.":
        "What @ reports to the United Nations (Comtrade) is lower: # Mt imported. SIAP's balance or what exporting countries report is used.",
    "SIAP: balanzas disponibilidad-consumo de @": "SIAP: availability–consumption balances for @",
    "USDA PSD: balance y proyección de @": "USDA PSD: @ balance and projection", "consultado el # de @": "retrieved # @",
    "Banco Mundial: precio internacional de @": "World Bank: international @ prices",
    ": balanzas disponibilidad-consumo del SIAP (@ y amarillo, @, @ y @; ciclo comercial @–@ con los meses que faltan estimados); @ por color con el avance de siembras y cosechas por variedad del SIAP; balance y proyección de @ y del mundo del USDA (FAS, PSD Online); precio internacional mensual del Banco Mundial (Pink Sheet) y del FMI (@), con el tipo de cambio de la Reserva Federal; mayoreo de @ básicos del SNIIM (semanal). El comercio de @ que @ reporta a Comtrade queda muy por debajo del de la balanza del SIAP y del que reportan los países exportadores: se usa la balanza o, si no la hay, el mayor de los dos.":
        ": SIAP availability–consumption balances (@ and yellow, @, @ and @; @–@ marketing year with the missing months estimated); @ by color from SIAP's planting and harvest progress by variety; balance and projection for @ and the world from USDA (FAS, PSD Online); monthly international prices from the World Bank (Pink Sheet) and the IMF (@), at the Federal Reserve exchange rate; SNIIM wholesale prices of basic @ (weekly). The @ trade that @ reports to Comtrade is far below SIAP's balance and what exporting countries report: the balance is used or, without it, the larger of the two.",
    ": precio de mayoreo en Toronto y Montreal por país de origen (Agriculture and Agri-Food Canada, InfoHort, diario) con el tipo de cambio DEXCAUS de la Reserva Federal.":
        ": wholesale prices in Toronto and Montreal by country of origin (Agriculture and Agri-Food Canada, InfoHort, daily) at the Federal Reserve DEXCAUS exchange rate.",
    ": matriz detallada de comercio de FAOSTAT # y ruta mínima por programación lineal (problema de transporte).":
        ": FAOSTAT # detailed trade matrix and minimum route by linear programming (transportation problem).",
    "en la lista de la izquierda. Puedes buscarlo o filtrar @, @ y @.": "in the list on the left. You can search for it or filter @, @ and @.",
    "No hay precios de frontera ni de centrales de abasto para este producto en los meses de cosecha del estado.":
        "There are no border or wholesale market prices for this product in the state's harvest months.",
    "Importación oficial · US$# mil M": "Official imports · US$# billion", "necesaria según modelo: # Mt": "required by the model: # Mt",
    "# mil t ·": "# thousand t ·", "Kenya": "Kenya", "Jordan": "Jordan", "United Arab Emirates": "United Arab Emirates",
    "Tortillerías": "Tortilla shops", "Panaderías": "Bakeries", "Bolsa # Gr": "# g bag",
    "Negro": "Black", "Pinto": "Pinto", "Peruano": "Peruano", "Bayo": "Bayo", "Mayocoba": "Mayocoba", "Azufrado": "Azufrado",
    "Grande Entero": "Large, whole", "Chico Quebrado": "Small, broken", "Pulido": "Milled", "Pulido @": "Milled, @", "Chico": "Small", "Grande": "Large",
    "@ #% · @ #%": "@ #% · @ #%", "@, @, @, @, @, @, @, @, @, @, @, @, @": "@, @, @, @, @, @, @, @, @, @, @, @, @",
    "Fracciones arancelarias (SA): # # # #": "Tariff lines (HS): # # # #",
    "# productos agrícolas en # países": "# crops in # countries", "# productos agrícolas, de la parcela al plato": "# crops, from field to plate", "De lo que exporta la región en estos productos,": "Of what the region exports in these products,",
    "Exporta en estos # productos": "Exports in these # products", "Sus principales clientes (todos estos productos)": "Its main customers (all these products)",
    "col, @, chile, @, @, @, @, @, @, @, @, @, chile, @, @, @, @, berries": "cabbage, @, chili, @, @, @, @, @, @, @, @, @, chili, @, @, @, @, berries",
    "En @ la FAO reporta # mil t en #; el SIAP registra # Mt en # Para comparar países se usa FAOSTAT en todos.":
        "In @ FAO reports # thousand t in #; SIAP records # Mt in # FAOSTAT is used for all to compare countries.",
    # notas de productos (data/productos.js)
    "@ blanco: tortilla, masa y harina. El cierre municipal del SIAP no separa colores; la parte blanca de cada estado sale del avance mensual por variedad (incluye azul, pozolero y de color, menos de #%). Disponibilidad per cápita del Panorama (todos los usos).":
        "@, white: tortillas, dough and flour. SIAP's municipal closing data does not split colors; each state's white share comes from the monthly progress report by variety (includes blue, pozole and colored corn, under #%). Per-capita availability from the Panorama (all uses).",
    "@ amarillo: alimento balanceado (pecuario) e industria (almidón, fructosa). Casi todo se importa de @ El Panorama no publica consumo per cápita: se usa el consumo aparente (producción + importación − exportación) entre la población, y la demanda se reparte por población (aproximación: el consumo real sigue a la ganadería y la industria).":
        "@, yellow: compound feed (livestock) and industry (starch, fructose). Almost all is imported from the @ The Panorama does not publish per-capita consumption: apparent consumption (production + imports − exports) divided by population is used, and demand is split by population (an approximation: actual use follows livestock and industry).",
    "@ (Phaseolus vulgaris), todas las variedades: negro, pinto, @, azufrado, peruano y otros.": "@ (Phaseolus vulgaris), all varieties: black, pinto, @, azufrado, peruano and others.",
    "@ @: panificable (harinero, se importa) y cristalino (duro, para pasta; se exporta). Consumo per cápita del Panorama: # kg panificable + # kg cristalino.":
        "@ @: bread wheat (for flour, imported) and durum (for pasta; exported). Per-capita consumption from the Panorama: # kg bread + # kg durum.",
    "@ @: alimento balanceado (pecuario). El Panorama no publica consumo per cápita: se usa el consumo aparente y la demanda se reparte por población (aproximación).":
        "@ @: compound feed (livestock). The Panorama does not publish per-capita consumption: apparent consumption is used and demand is split by population (an approximation).",
    "@ palay (con cáscara) en la producción; el comercio incluye @ con cáscara, descascarillado y blanco, convertido a equivalente palay (blanco ÷ #).":
        "Paddy @ (unhusked) in production; trade includes paddy, husked and milled @, converted to paddy equivalent (milled ÷ #).",
    "@ (@ @): casi toda se importa para molienda (pasta para alimento balanceado y aceite). Disponibilidad per cápita del Panorama (todos los usos).":
        "@ (@ @): almost all is imported for crushing (meal for compound feed and oil). Per-capita availability from the Panorama (all uses).",
    "@ @: casi toda es maltera (cerveza). El Panorama no publica consumo per cápita: se usa el consumo aparente y la demanda se reparte por población (aproximación).":
        "@ @: almost all is malting barley (beer). The Panorama does not publish per-capita consumption: apparent consumption is used and demand is split by population (an approximation).",
    "@ @ (humano y forrajero). @ exporta cerca de la mitad, sobre todo @ blanco grande de @ y @.":
        "@ @ (food and feed). @ exports about half, mostly large white @ from @ and @.",
})
for _pre_es, _pre_en in (("No se calcula cuánto llega al productor: ", "The share reaching the producer is not computed: "),
                         ("Esta cadena compara precios de productos distintos: ", "This chain compares prices of different products: ")):
    EXTRA[_pre_es + "El precio al consumidor es de tortilla de @: de # kg de @ salen cerca de # kg de tortilla, con molienda, gas y mano de obra de por medio."] = (
        _pre_en + "The consumer price is for @ tortillas: # kg of @ yields about # kg of tortillas, with milling, gas and labor in between.")
    EXTRA[_pre_es + "El precio al consumidor es de harina de @ empacada; el rural es de @."] = _pre_en + "The consumer price is for packaged @ flour; the farm-gate price is for @."
    EXTRA[_pre_es + "El precio rural es de @ palay (con cáscara); el mayoreo y el consumidor son de @ pulido: de # kg de palay salen cerca de # kg de pulido."] = (
        _pre_en + "The farm-gate price is for paddy @; wholesale and consumer prices are for milled @: # kg of paddy yields about # kg of milled rice.")
for _n in (3, 4, 5):
    EXTRA["Principales exportadores #/#: " + ", ".join(["@ #%"] * _n) + " del comercio mundial."] = "Main exporters #/#: " + ", ".join(["@ #%"] * _n) + " of world trade."
    _l = ["@ #%"] * _n
    _l[1] = "Unión Europea #%"
    _le = ["@ #%"] * _n
    _le[1] = "European Union #%"
    EXTRA["Principales exportadores #/#: " + ", ".join(_l) + " del comercio mundial."] = "Main exporters #/#: " + ", ".join(_le) + " of world trade."
EXTRA["# señales en # productos. Umbrales: precio ±#% en dos semanas, ±#% contra hace un año; pronóstico ±#% en # semanas (solo si suele fallar menos de ±#%); embarques de @ ±#% contra hace un año; precio internacional de @ ±#% en el mes o ±#% contra hace un año. Detalle en cada producto."] = (
    "# signals in # products. Thresholds: price ±#% in two weeks, ±#% vs. a year ago; forecast ±#% in # weeks (only if it is usually off by less than ±#%); shipments from @ ±#% vs. a year ago; international prices of @ ±#% in the month or ±#% vs. a year ago. Details in each product.")
# Variantes con unidades (Mt, mil t, t) y listas de meses o estados
_U = [("Mt", "Mt"), ("mil t", "thousand t"), ("t", "t")]
for _a, _ae in _U:
    for _b, _be in _U:
        EXTRA[f"Según el cierre del SIAP, la producción pasó de # {_a} (#) a # {_b} (#%)."] = (
            f"According to the SIAP closing data, production went from # {_ae} (#) to # {_be} (#%).")
        EXTRA[f"Ojo: el Panorama calcula su consumo con una producción # de # {_a}, distinta de la del cierre del SIAP (# {_b}; otra definición del producto), así que su consumo por persona no es del todo comparable con estas cifras."] = (
            f"Note: the Panorama computes its consumption with a # production of # {_ae}, different from the SIAP closing figure (# {_be}; another product definition), so its per-capita consumption is not fully comparable with these figures.")
_LISTA = {1: ("@", "@"), 2: ("@ y @", "@ and @"), 3: ("@, @ y @", "@, @ and @"), 4: ("@, @, @ y @", "@, @, @ and @")}
for _n, (_es, _en) in _LISTA.items():
    EXTRA[f"Mejores precios con producto mexicano: {_es} en @ Mes a mes, en"] = f"Best prices with Mexican product: {_en} in the @ Month by month, in"
    EXTRA[f"Mejores precios con producto mexicano: {_es} en @"] = f"Best prices with Mexican product: {_en} in the @"
    EXTRA[f"Mejores precios con producto mexicano: {_es} · @ aporta #% de todo lo que se embarca en @ (incluida su producción)"] = (
        f"Best prices with Mexican product: {_en} · @ supplies #% of everything shipped in the @ (including its own production)")
    EXTRA[f"No entran al total nacional {_es}: en algún año su avance registra más cosecha o superficie de la que el estado produce en todo el año (probable error de captura del SIAP)."] = (
        f"Not included in the national total: {_en}. In some year their progress report records more harvest or area than the state produces in a whole year (probable SIAP data-entry error).")
EXTRA["@ aporta #% de todo lo que se embarca en @ (incluida su producción)"] = "@ supplies #% of everything shipped in the @ (including its own production)"
# "Mejores meses" del USDA: cada mes con su precio, con producto mexicano o fuera de su temporada
import itertools as _it
_A = ("@ (US$#/kg, @ #% de lo embarcado)", "@ (US$#/kg, @ #% of shipments)")
_B = ("@ (US$#/kg, fuera de la temporada de @)", "@ (US$#/kg, outside @ season)")
for _n in range(1, 5):
    for _comb in _it.product((_A, _B), repeat=_n):
        EXTRA[" · ".join(c[0] for c in _comb) + ". Precio mediano del año: US$#/kg."] = " · ".join(c[1] for c in _comb) + ". Median price of the year: US$#/kg."
# Noviembre de 2026: botón de Analizar precios, etiqueta de fuente y lista de productos solo con gráfico (si se pintaron en español
# antes de cambiar a inglés; los gráficos mismos se escriben en inglés en js/graficos.js)
EXTRA.update({"Analizar precios": "Analyze prices", "USDA AMS": "USDA AMS", "Solo precio en la frontera": "Border price only",
              "US$# la caja": "US$# per box", "US$# la caja · mixto": "US$# per box · mixed", "Sin producción SIAP": "No SIAP production",
              "<#% con lluvia fuerte": "<#% with heavy rain",
              # precio de anaquel (BLS) en la cadena de precios y en la tabla de fuentes
              "USDA · BLS": "USDA · BLS", "BLS: precio de anaquel en @": "BLS: supermarket shelf price in @"})
# Noviembre de 2026: notas de datos de las 14 hortalizas que cotiza el USDA (balance, exportar y vista EE. UU.)
EXTRA.update({'Comercio: fracción # Producción nacional muy pequeña; sin consumo oficial: se usa el consumo aparente.': 'Trade: tariff line # National production is very small; no official consumption: apparent consumption is used.',
    'Logística (# t movidas entre entidades e importación)': 'Logistics (# t moved between states and imported)',
    '(referencia) · población # M (CONAPO #)': '(reference) · population # M (CONAPO #)',
    'Comercio ESTIMADO: la fracción # agrupa @, @, salsifí y apionabo; se reparte entre @ y @ en proporción a la producción SIAP. La exportación supera la producción SIAP: el balance usa el consumo de los hogares (ENIGH #) como referencia.': 'ESTIMATED trade: tariff line # groups @, @, salsify and celeriac; it is split between @ and @ in proportion to SIAP production. Exports exceed SIAP production: the balance uses household consumption (ENIGH #) as the reference.',
    '@ madura (de castilla y de invierno: kabocha, butternut, spaghetti, bellota); distinta de la @. Sin comercio propio: la fracción # ya está asignada a @ (no se duplica). Sin consumo oficial: se usa el consumo aparente.': 'Mature @ (pumpkin and winter squash: kabocha, butternut, spaghetti, acorn); different from @. No trade of its own: tariff line # is already assigned to @ (not double-counted). No official consumption: apparent consumption is used.',
    'Embarques semanales que el USDA registra en los cruces con @ (reporte National Shipping Point Trends, # cwt = # t). No cubre todos los pasos.': 'Weekly shipments the USDA records at the crossings with @ (National Shipping Point Trends report, # cwt = # t). It does not cover every crossing.',
    'Sin fracción arancelaria propia (va en # "las demás @"): la exportación se estima con lo que el USDA registra que cruzó de @. Sin consumo oficial: se usa el consumo aparente.': 'No tariff line of its own (it falls under # "other @"): exports are estimated from what the USDA records crossing from @. No official consumption: apparent consumption is used.',
    'Comercio ESTIMADO: la fracción # agrupa coles, colinabo y @; se reparte entre col y @ en proporción a la producción SIAP. Consumo de referencia: "col, repollo y otras coles" en las compras de los hogares (ENIGH #).': 'ESTIMATED trade: tariff line # groups cabbages, kohlrabi and @; it is split between cabbage and @ in proportion to SIAP production. Reference consumption: "cabbage and other brassicas" in household purchases (ENIGH #).',
    'Col mediana': 'Medium cabbage',
    'Col grande': 'Large cabbage',
    'Comercio: fracción # Casi toda se exporta: el consumo aparente es casi nulo.': 'Trade: tariff line # Almost all of it is exported: apparent consumption is close to zero.',
    '@ o @ dulce en fresco (distinto del @). Sin fracción arancelaria propia (va en # "las demás @"): la exportación se estima con lo que el USDA registra que cruzó de @. Consumo de referencia: compras de los hogares (ENIGH #); el consumo aparente es mayor porque incluye @ y esquites fuera del hogar.': 'Fresh @ or sweet @ (different from @). No tariff line of its own (it falls under # "other @"): exports are estimated from what the USDA records crossing from @. Reference consumption: household purchases (ENIGH #); apparent consumption is higher because it includes @ and esquites eaten away from home.',
    '@ grande': 'Large @',
    '@ mediano': 'Medium @',
    '@ redondo': 'Round @',
    'Comercio: fracción # Sin consumo oficial propio (la ENIGH la agrupa con acelga, verdolaga y quintonil): se usa el consumo aparente.': 'Trade: tariff line # No official consumption of its own (ENIGH groups it with chard, purslane and amaranth greens): apparent consumption is used.',
    'Comercio ESTIMADO: parte de la fracción # (coles, colinabo y @), repartida con la col en proporción a la producción SIAP. Sin consumo oficial: se usa el consumo aparente.': 'ESTIMATED trade: part of tariff line # (cabbages, kohlrabi and @), split with cabbage in proportion to SIAP production. No official consumption: apparent consumption is used.',
    'Sin fracción arancelaria propia (va en #) ni registro de cruces del USDA: sin comercio exterior. Sin consumo oficial: se usa el consumo aparente (producción).': 'No tariff line of its own (it falls under #) and no USDA crossing records: no foreign trade. No official consumption: apparent consumption (production) is used.',
    'Sin comercio propio: la fracción # (puerros y demás aliáceas) es sobre todo @. Sin consumo oficial: se usa el consumo aparente (producción).': 'No trade of its own: tariff line # (leeks and other alliums) is mostly @. No official consumption: apparent consumption (production) is used.',
    'Comercio: fracción # (frijoles y ejotes frescos). La exportación oficial deja un consumo aparente muy bajo: el balance usa el consumo de los hogares (ENIGH #) como referencia.': 'Trade: tariff line # (fresh beans and green beans). Official exports leave a very low apparent consumption: the balance uses household consumption (ENIGH #) as the reference.',
    'Comercio: fracción # La exportación oficial supera la producción SIAP, por lo que no hay consumo aparente: como referencia se usa lo que se importa por persona (piso del consumo).': 'Trade: tariff line # Official exports exceed SIAP production, so there is no apparent consumption: imports per person are used as the reference (consumption floor).',
    '@, @, @, @, @, @, @, @, @, berries, @, @, @, @, @, @, @': '@, @, @, @, @, @, @, @, @, berries, @, @, @, @, @, @, @',
    'Comercio: subpartida # (UN Comtrade, reporte de @).': 'Trade: subheading # (UN Comtrade, as reported by @).',
    'Comercio de la subpartida # que incluye @, salsifí y apionabo (UN Comtrade, reporte de @).': 'Trade of subheading #, which includes @, salsify and celeriac (UN Comtrade, as reported by @).',
    '@ madura (pumpkins) de mercado fresco. Sin comercio propio: la subpartida # está asignada a @.': 'Fresh-market mature @ (pumpkins). No trade of its own: subheading # is assigned to @.',
    'Comercio estimado: la subpartida # (coles, colinabo, @) se reparte entre col y @ según la producción NASS (UN Comtrade, reporte de @).': 'Estimated trade: subheading # (cabbages, kohlrabi, @) is split between cabbage and @ according to NASS production (UN Comtrade, as reported by @).',
    'Precio FOB en la frontera (McAllen US$#). En los mercados terminales el producto mexicano se vende #% más barato que en la frontera: flete, merma y margen del mayorista.': "FOB price at the border (McAllen US$#). In terminal markets Mexican product sells #% cheaper than at the border: freight, shrink and the wholesaler's margin.",
    "@ (@ dulce) de mercado fresco. Sin comercio: el SA lo agrupa en # ('las demás @'); el consumo aparente es solo la producción.": "Fresh-market @ (sweet @). No trade: the HS groups it under # ('other @'); apparent consumption is production only.",
    'Producción total (fresco y proceso): NASS reserva la de mercado fresco. Comercio estimado: parte de la subpartida # repartida con la col según la producción NASS (UN Comtrade).': 'Total production (fresh and processing): NASS withholds the fresh-market figure. Estimated trade: part of subheading # split with cabbage according to NASS production (UN Comtrade).',
    '@ (snap beans) de mercado fresco. Comercio: subpartida # (UN Comtrade, reporte de @).': 'Fresh-market @ (snap beans). Trade: subheading # (UN Comtrade, as reported by @).',
    'Precio FOB en la frontera (Nogales US$#).': 'FOB price at the border (Nogales US$#).',
    'Producción total (fresco y proceso): NASS reserva la de mercado fresco. Comercio: subpartida # (UN Comtrade, reporte de @).': 'Total production (fresh and processing): NASS withholds the fresh-market figure. Trade: subheading # (UN Comtrade, as reported by @).'})
# RONDA5-FIN
for _k, _v in list(EXTRA.items()):
    assert fichas(_k) == fichas(_v), (_k, _v)


def main():
    with open(ENTRADA, encoding="utf-8") as f:
        plantillas = json.load(f)
    esperadas = set(plantillas)
    faltan = [p for p in plantillas if p not in T]
    sobran = [k for k in T if k not in esperadas]
    errores = []
    for k, v in T.items():
        if fichas(k) != fichas(v):
            errores.append((k, v))
    if faltan or sobran or errores:
        for p in faltan:
            print("FALTA:", json.dumps(p, ensure_ascii=False))
        for k in sobran:
            print("SOBRA:", json.dumps(k, ensure_ascii=False))
        for k, v in errores:
            print("ORDEN @/#:", json.dumps(k, ensure_ascii=False), "->", json.dumps(v, ensure_ascii=False))
        sys.exit("Traducción incompleta o inválida: %d faltan, %d sobran, %d con @/# distintos"
                 % (len(faltan), len(sobran), len(errores)))
    assert len(T) == len(plantillas)
    salida = {p: T[p] for p in plantillas}
    salida.update(EXTRA)   # plantillas añadidas después de la recolección (plural correcto del nivel regional)
    # el navegador compara con los espacios y saltos de línea reducidos a un espacio (js/idioma.js, normalizar)
    salida = {re.sub(r"\s+", " ", k): v for k, v in salida.items()}
    with open(SALIDA, "w", encoding="utf-8", newline="\n") as f:
        f.write("// Plantillas de traducción al inglés (ver js/idioma.js). Generado por scripts/traducir_en.py\n")
        f.write("window.TRADUCCION_EN = " + json.dumps(salida, ensure_ascii=False, indent=0) + ";\n")
    print("OK: %d plantillas traducidas; orden de @/# verificado -> %s" % (len(salida), SALIDA))


# Fase 1 del rediseño (23 dic 2026): rutas estimadas, escala naranja–gris–azul y aviso de precio en la frontera
EXTRA.update({
    "Autosuficiencia municipal: @": "Municipal self-sufficiency: @", "Producción municipal: @": "Municipal production: @",
    "Rendimiento vs. promedio nacional: @": "Yield vs. national average: @",
    "> #% del promedio": "> #% of average", "Promedio nacional: # t/ha": "National average: # t/ha",
    "Rutas estimadas": "Estimated routes", "Faltante estimado": "Estimated shortfall",
    "Rutas entre estados que calcula el modelo; no son embarques observados": "Routes between states calculated by the model; not observed shipments",
    "Demanda que el modelo no alcanza a cubrir con producción nacional; no es la importación oficial": "Demand the model cannot cover with domestic production; not official imports",
    "Ruta estimada por el modelo": "Route estimated by the model", "Faltante estimado por el modelo": "Shortfall estimated by the model",
    "Faltante estimado, no es importación oficial": "Estimated shortfall, not official imports",
    "Importación: reparto por región estimado": "Imports: split by region is estimated",
    "El color de cada estado dice si su producción alcanza para su población (@: le falta; gris: le alcanza; azul: le sobra). Activa": "Each state's color shows whether its production is enough for its population (@: short; gray: enough; blue: surplus). Turn on",
    "El USDA sí publica el precio diario de @ en la frontera (gráfica más abajo). Falta su promedio anual por cruce, así que el neto de exportar no se calcula.": "USDA does publish the daily border price for @ (chart below). Its annual average by crossing is missing, so the export net is not calculated.",
    "El USDA sí publica el precio diario de @ en la frontera, pero falta su promedio anual por cruce para calcular el neto de exportar: la tabla solo compara centrales de abasto. Que no aparezca exportar no significa que no convenga.": "USDA does publish the daily border price for @, but its annual average by crossing, needed for the export net, is missing: the table only compares Mexican wholesale markets. Exporting not being listed does not mean it is not worthwhile.",
})
EXTRA.update(variantes({"Importación oficial: {t}": "Official imports: {t}"}))


if __name__ == "__main__":
    main()
