"""
Historia semanal del USDA que no se puede perder: embarques por origen (toneladas) y precio de referencia (US$/kg).

Las descargas crudas (data/fuentes) viven en la caché de GitHub Actions, que se borra si pasan más de 7 días sin usarse.
El 25 de noviembre de 2026 pasó eso: quedaron solo dos años y el pronóstico de precio desapareció del sitio. Por eso el
resumen semanal se guarda aparte, en data/historia_usda.json, que sí va en el repositorio (collecta_web/mapa/data).
Las semanas que traen las descargas mandan; las anteriores salen de este archivo.

La usan scripts/procesar_embarques.py y scripts/procesar_pronostico.py. No se ejecuta sola.
"""
import json
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ARCHIVO = RAIZ / "data" / "historia_usda.json"


def leer():
    return json.loads(ARCHIVO.read_text(encoding="utf-8")) if ARCHIVO.exists() else {}


def _guardar(clave, valor):
    h = leer()
    h[clave] = valor
    h["generado"] = date.today().isoformat()
    ARCHIVO.write_text(json.dumps(h, ensure_ascii=False, separators=(",", ":"), sort_keys=True), encoding="utf-8")


def completar_embarques(vol):
    """vol: {producto: {origen: {lunes: t}}} de las descargas. Le agrega las semanas anteriores guardadas y guarda todo."""
    primera = min(s for k in vol.values() for o in k.values() for s in o)
    agregadas = set()
    for k, os_ in leer().get("embarques", {}).items():
        for o, serie in os_.items():
            for s, t in serie.items():
                d = date.fromisoformat(s)
                if d < primera:
                    vol[k][o][d] = t
                    agregadas.add(d)
    _guardar("embarques", {k: {o: {s.isoformat(): round(t, 1) for s, t in sorted(serie.items()) if t} for o, serie in os_.items()}
                           for k, os_ in vol.items()})
    if agregadas:
        print(f"Historia guardada: {len(agregadas)} semanas anteriores a {primera}")


def completar_precios(precios, referencias):
    """precios: {producto: {"mayoreo"|"frontera": {lunes: US$/kg}}}. Igual que arriba, por serie: solo se usa lo guardado si
    es de la misma mercancía y empaque. La primera semana descargada puede venir a medias: ahí manda la historia."""
    guardados = leer().get("precios", {})
    for k, ref in referencias.items():
        for tipo, r in ref.items():
            g = guardados.get(k, {}).get(tipo)
            if not g or g["ref"] != list(r):
                continue
            serie = precios.setdefault(k, {}).setdefault(tipo, {})
            primera = min(serie, default=date.max)
            serie.update({date.fromisoformat(s): v for s, v in g["serie"].items() if date.fromisoformat(s) <= primera})
    _guardar("precios", {k: {t: {"ref": list(referencias[k][t]), "serie": {s.isoformat(): round(v, 4) for s, v in sorted(por.items())}}
                             for t, por in d.items() if por} for k, d in precios.items()})
    return precios


def no_encoger(destino, variable, primera_nueva):
    """Candado: si el archivo publicado empieza antes que el nuevo, algo se perdió. Se detiene y se conserva el publicado."""
    if not destino.exists():
        return
    t = destino.read_text(encoding="utf-8")
    if f"window.{variable}" not in t:
        return
    antes = json.loads(t[t.index("{"):t.rindex("}") + 1])["semanas"][0]
    if antes < primera_nueva:
        raise SystemExit(f"{destino.name}: la historia empezaba en {antes} y ahora empezaría en {primera_nueva}. No se "
                         "reemplaza. Revisa data/historia_usda.json o corre el flujo con inicial = true.")
