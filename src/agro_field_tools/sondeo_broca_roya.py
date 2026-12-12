"""Utilidades de sondeo de broca y roya en café.

Método de cálculo (porcentajes directos sobre la muestra contada):

- Broca (%): frutos brocados / frutos totales contados x 100.
- Incidencia de roya (%): hojas con roya / hojas totales contadas x 100.
- Severidad de roya (%): promedio de la severidad estimada por hoja
  afectada, según la escala que use el evaluador en campo.

Los datos de ejemplo de este repositorio son SINTÉTICOS, inventados para
probar el cálculo. Nunca se publican datos reales de caficultores.
La interpretación agronómica (umbrales y decisiones de manejo) depende del
contexto del lote y de la recomendación técnica vigente; esta herramienta
solo calcula los porcentajes de la muestra.
"""


import math as _math


def _exigir_finito(*valores):
    """Rechaza NaN e infinitos: una cifra no finita no es un dato de campo.

    Sin este control, ``nan`` supera toda comparación (``nan < 0`` es
    falso) y el cálculo devuelve ``nan``/``inf`` en silencio, que en
    campo se lee como un número más. Regla de la casa: si no se sabe,
    se declara; jamás se entrega una cifra inventada por la aritmética.
    """
    for v in valores:
        if not _math.isfinite(v):
            raise ValueError("Los valores deben ser números finitos.")


def porcentaje(parte, total):
    """Porcentaje de una parte sobre el total contado."""
    _exigir_finito(parte, total)
    if total <= 0:
        raise ValueError("El total contado debe ser mayor que cero.")
    if parte < 0 or parte > total:
        raise ValueError("La parte debe estar entre 0 y el total.")
    return parte / total * 100.0


def broca_porcentaje(frutos_brocados, frutos_totales):
    return porcentaje(frutos_brocados, frutos_totales)


def roya_incidencia_porcentaje(hojas_con_roya, hojas_totales):
    return porcentaje(hojas_con_roya, hojas_totales)


def roya_severidad_promedio(severidades_por_hoja):
    """Promedio de severidades estimadas por hoja afectada (lista en %)."""
    valores = list(severidades_por_hoja)
    _exigir_finito(*valores)
    if not valores:
        raise ValueError("Se necesita al menos una hoja evaluada.")
    if any(v < 0 or v > 100 for v in valores):
        raise ValueError("Cada severidad debe estar entre 0 y 100.")
    return sum(valores) / len(valores)


def resumen_sondeo(frutos_brocados, frutos_totales,
                   hojas_con_roya, hojas_totales, severidades=()):
    """Resumen del sondeo con los tres indicadores."""
    resumen = {
        "broca_pct": broca_porcentaje(frutos_brocados, frutos_totales),
        "roya_incidencia_pct": roya_incidencia_porcentaje(
            hojas_con_roya, hojas_totales
        ),
    }
    if severidades:
        resumen["roya_severidad_promedio_pct"] = roya_severidad_promedio(
            severidades
        )
    return resumen


if __name__ == "__main__":
    # Ejemplo SINTÉTICO, no es un lote real.
    print(resumen_sondeo(12, 500, 45, 300, [5, 10, 15, 20]))
