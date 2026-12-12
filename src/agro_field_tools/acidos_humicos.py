"""Calculadora de dosis de ácidos húmicos.

Fuente de los rangos predefinidos: Lucas Mateo Tabares Franco,
«Ácidos húmicos y sustancias húmicas» (DOI 10.5281/zenodo.24703631),
capítulo 7, páginas 119-124, ficha verificada de la casa el 2026-12-02.

Advertencia: son rangos de la literatura revisada en el libro, dependen de la
concentración del producto y las dosis entre productos NO son intercambiables.
Verifique siempre la etiqueta, la concentración y haga prueba en lote pequeño
antes de aplicar en todo el cultivo.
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

# Rangos del capítulo 7 del libro (DOI 10.5281/zenodo.24703631).
PREDEFINIDOS = {
    "cafe_vivero": {
        "descripcion": "Café en vivero: 100 mL en 10 L de agua, 50 mL por planta, "
                       "4 aplicaciones cada 15 días.",
        "dosis_ml_por_litro": 10.0,  # 100 mL / 10 L
        "ml_por_planta": 50.0,
        "aplicaciones": 4,
        "intervalo_dias": 15,
    },
    "platano_vivero": {
        "descripcion": "Plátano en vivero: 25 mL/L, 50 mL por planta, "
                       "4 o más aplicaciones cada 15 días.",
        "dosis_ml_por_litro": 25.0,
        "ml_por_planta": 50.0,
        "aplicaciones": 4,
        "intervalo_dias": 15,
    },
    "aguacate_hass_vivero": {
        "descripcion": "Aguacate Hass solo en vivero: 5-15 mL/L en sustrato. "
                       "En campo el libro no da base para recomendar.",
        "dosis_ml_por_litro_min": 5.0,
        "dosis_ml_por_litro_max": 15.0,
    },
    "vivero_drench_rango": {
        "descripcion": "Vivero en drench, rango general: 3-25 mL/L, "
                       "50 mL por planta, cada 15 días.",
        "dosis_ml_por_litro_min": 3.0,
        "dosis_ml_por_litro_max": 25.0,
        "ml_por_planta": 50.0,
        "intervalo_dias": 15,
    },
    "foliar_general": {
        "descripcion": "Foliar general: 0,5-3 mL/L según cultivo y producto.",
        "dosis_ml_por_litro_min": 0.5,
        "dosis_ml_por_litro_max": 3.0,
    },
    "suelo_liquido": {
        "descripcion": "Suelo/drench líquidos: 5-20 L/ha por ciclo, fraccionados.",
        "litros_por_hectarea_min": 5.0,
        "litros_por_hectarea_max": 20.0,
    },
}


def producto_para_tanque(dosis_ml_por_litro, litros_tanque):
    """Mililitros de producto para preparar un tanque a la dosis dada."""
    _exigir_finito(dosis_ml_por_litro, litros_tanque)
    if dosis_ml_por_litro < 0 or litros_tanque < 0:
        raise ValueError("La dosis y el volumen no pueden ser negativos.")
    return dosis_ml_por_litro * litros_tanque


def mezcla_para_plantas(num_plantas, ml_por_planta, dosis_ml_por_litro):
    """Mezcla total para aplicar un volumen fijo por planta.

    Devuelve dict con litros de mezcla y mililitros de producto.
    Ejemplo café vivero: 1000 plantas x 50 mL = 50 L de mezcla;
    a 10 mL/L son 500 mL de producto.
    """
    _exigir_finito(num_plantas, ml_por_planta, dosis_ml_por_litro)
    if num_plantas < 0 or ml_por_planta < 0 or dosis_ml_por_litro < 0:
        raise ValueError("Los valores no pueden ser negativos.")
    litros_mezcla = num_plantas * ml_por_planta / 1000.0
    return {
        "litros_mezcla": litros_mezcla,
        "ml_producto": producto_para_tanque(dosis_ml_por_litro, litros_mezcla),
    }


def total_ciclo(ml_producto_por_aplicacion, aplicaciones):
    """Producto total del ciclo completo de aplicaciones."""
    _exigir_finito(ml_producto_por_aplicacion, aplicaciones)
    if ml_producto_por_aplicacion < 0 or aplicaciones < 0:
        raise ValueError("Los valores no pueden ser negativos.")
    return ml_producto_por_aplicacion * aplicaciones


if __name__ == "__main__":
    cafe = PREDEFINIDOS["cafe_vivero"]
    print(cafe["descripcion"])
    resultado = mezcla_para_plantas(
        1000, cafe["ml_por_planta"], cafe["dosis_ml_por_litro"]
    )
    print("1000 plantas:", resultado)
    print(
        "Ciclo de 4 aplicaciones (mL):",
        total_ciclo(resultado["ml_producto"], cafe["aplicaciones"]),
    )
