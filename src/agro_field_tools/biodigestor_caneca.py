"""Dimensionador de biodigestor en caneca para la finca.

Números del piloto documentado de la casa (curso y libro «Producción de
biogás en caneca para la finca», módulos 1 y 2 entregados el 2026-12-03):

- Caneca de 200 L cargada solo hasta 136 L: 68 kg de estiércol porcino
  + 68 L de agua, dejando 64 L libres como cámara de gas.
- Rendimiento del lote piloto: 2,7-4,0 m3 de biogás por lote, con
  retención de 15-25 días (aprox. 0,11-0,27 m3/día).
- Biogás por kg de estiércol: 0,040-0,059 m3/kg (tabla general de la casa).
- Energía eléctrica de referencia: 1,25 kWh por m3 de biogás.

Límites declarados: la caneca por lotes es una adaptación didáctica, no el
estándar domiciliario FAO. La retención depende de la temperatura del sitio
y la dilución exacta sigue en ajuste según materia seca del estiércol fresco.
Estos números dimensionan un piloto para aprender, no garantizan producción.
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

CANECA_LITROS = 200.0
CARGA_ESTIERCOL_KG = 68.0
CARGA_AGUA_LITROS = 68.0
VOLUMEN_UTIL_LITROS = 136.0
CAMARA_GAS_LITROS = 64.0
BIOGAS_M3_POR_KG_MIN = 0.040
BIOGAS_M3_POR_KG_MAX = 0.059
KWH_POR_M3 = 1.25
RETENCION_DIAS_MIN = 15
RETENCION_DIAS_MAX = 25


def biogas_por_carga(kg_estiercol):
    """Rango de biogás (m3) esperado de una carga de estiércol."""
    _exigir_finito(kg_estiercol)
    if kg_estiercol < 0:
        raise ValueError("La carga no puede ser negativa.")
    return (
        kg_estiercol * BIOGAS_M3_POR_KG_MIN,
        kg_estiercol * BIOGAS_M3_POR_KG_MAX,
    )


def energia_kwh(m3_biogas):
    """Energía eléctrica de referencia para un volumen de biogás."""
    _exigir_finito(m3_biogas)
    if m3_biogas < 0:
        raise ValueError("El volumen no puede ser negativo.")
    return m3_biogas * KWH_POR_M3


def canecas_para_flujo_diario(kg_estiercol_dia, retencion_dias):
    """Canecas piloto necesarias para procesar un flujo diario por lotes.

    Cada caneca recibe 68 kg por carga y esa carga ocupa la caneca durante
    toda la retención. Es una estimación de planificación del piloto.
    """
    _exigir_finito(kg_estiercol_dia, retencion_dias)
    if kg_estiercol_dia < 0 or retencion_dias <= 0:
        raise ValueError("Flujo no negativo y retención mayor que cero.")
    import math

    cargas_en_proceso = kg_estiercol_dia * retencion_dias / CARGA_ESTIERCOL_KG
    return math.ceil(cargas_en_proceso)


if __name__ == "__main__":
    minimo, maximo = biogas_por_carga(CARGA_ESTIERCOL_KG)
    print(f"Carga piloto de {CARGA_ESTIERCOL_KG:.0f} kg: "
          f"{minimo:.1f}-{maximo:.1f} m3 de biogás por lote")
    print(f"Energía de referencia: {energia_kwh(minimo):.1f}-"
          f"{energia_kwh(maximo):.1f} kWh por lote")
    print("Canecas para 68 kg/día con retención de 20 días:",
          canecas_para_flujo_diario(68, 20))
