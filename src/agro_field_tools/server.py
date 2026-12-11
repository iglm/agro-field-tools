"""Servidor MCP (stdio, JSON-RPC) de Agro Field Tools.

Expone como herramientas MCP la lógica existente de los módulos
``acidos_humicos``, ``biodigestor_caneca`` y ``sondeo_broca_roya``,
sin inventar dosis, umbrales ni cifras: cada respuesta conserva la
fuente/DOI y las advertencias declaradas en esos módulos.

Autor: Lucas Mateo Tabares Franco. Cero dependencias, Python >= 3.11.
Transporte: mensajes JSON-RPC 2.0 delimitados por salto de línea en
stdin/stdout, como manda el transporte stdio de MCP.
"""

import json
import sys

from . import __version__
from . import acidos_humicos as ah
from . import biodigestor_caneca as bio
from . import sondeo_broca_roya as sondeo

FUENTE_HUMICOS = (
    "Lucas Mateo Tabares Franco, «Ácidos húmicos y sustancias húmicas» "
    "(DOI 10.5281/zenodo.24703631), capítulo 7, páginas 119-124."
)
ADVERTENCIA_HUMICOS = (
    "Son rangos de la literatura revisada en el libro, dependen de la "
    "concentración del producto y las dosis entre productos NO son "
    "intercambiables. Verifique siempre la etiqueta, la concentración y "
    "haga prueba en lote pequeño antes de aplicar en todo el cultivo."
)
FUENTE_BIODIGESTOR = (
    "Piloto documentado de la casa: curso y libro «Producción de biogás "
    "en caneca para la finca», módulos 1 y 2 (2026-12-03)."
)
ADVERTENCIA_BIODIGESTOR = (
    "La caneca por lotes es una adaptación didáctica, no el estándar "
    "domiciliario FAO. La retención depende de la temperatura del sitio "
    "y la dilución exacta sigue en ajuste según materia seca del "
    "estiércol fresco. Estos números dimensionan un piloto para "
    "aprender, no garantizan producción."
)
FUENTE_SONDEO = (
    "Método de cálculo: porcentajes directos sobre la muestra contada "
    "en campo (broca, incidencia y severidad promedio de roya)."
)
ADVERTENCIA_SONDEO = (
    "Esta herramienta solo calcula los porcentajes de la muestra. La "
    "interpretación agronómica (umbrales y decisiones de manejo) depende "
    "del contexto del lote y de la recomendación técnica vigente. Nunca "
    "se publican datos reales de caficultores; los ejemplos del "
    "repositorio son sintéticos."
)


def _num(args, nombre):
    valor = args.get(nombre)
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise ValueError(f"El argumento '{nombre}' debe ser un número.")
    return valor


# --- Herramientas: envuelven las funciones existentes, sin cifras nuevas ---

def _humicos_predefinidos(args):
    return {
        "predefinidos": ah.PREDEFINIDOS,
        "fuente": FUENTE_HUMICOS,
        "advertencia": ADVERTENCIA_HUMICOS,
    }


def _humicos_producto_para_tanque(args):
    dosis = _num(args, "dosis_ml_por_litro")
    litros = _num(args, "litros_tanque")
    return {
        "ml_producto": ah.producto_para_tanque(dosis, litros),
        "dosis_ml_por_litro": dosis,
        "litros_tanque": litros,
        "fuente": FUENTE_HUMICOS,
        "advertencia": ADVERTENCIA_HUMICOS,
    }


def _humicos_mezcla_para_plantas(args):
    resultado = ah.mezcla_para_plantas(
        _num(args, "num_plantas"),
        _num(args, "ml_por_planta"),
        _num(args, "dosis_ml_por_litro"),
    )
    return {**resultado, "fuente": FUENTE_HUMICOS,
            "advertencia": ADVERTENCIA_HUMICOS}


def _humicos_total_ciclo(args):
    return {
        "ml_producto_total_ciclo": ah.total_ciclo(
            _num(args, "ml_producto_por_aplicacion"),
            _num(args, "aplicaciones"),
        ),
        "fuente": FUENTE_HUMICOS,
        "advertencia": ADVERTENCIA_HUMICOS,
    }


def _biodigestor_biogas_por_carga(args):
    kg = _num(args, "kg_estiercol")
    minimo, maximo = bio.biogas_por_carga(kg)
    return {
        "kg_estiercol": kg,
        "biogas_m3_min": minimo,
        "biogas_m3_max": maximo,
        "energia_kwh_referencia_min": bio.energia_kwh(minimo),
        "energia_kwh_referencia_max": bio.energia_kwh(maximo),
        "piloto": {
            "caneca_litros": bio.CANECA_LITROS,
            "carga_estiercol_kg": bio.CARGA_ESTIERCOL_KG,
            "carga_agua_litros": bio.CARGA_AGUA_LITROS,
            "volumen_util_litros": bio.VOLUMEN_UTIL_LITROS,
            "camara_gas_litros": bio.CAMARA_GAS_LITROS,
            "retencion_dias_min": bio.RETENCION_DIAS_MIN,
            "retencion_dias_max": bio.RETENCION_DIAS_MAX,
        },
        "fuente": FUENTE_BIODIGESTOR,
        "advertencia": ADVERTENCIA_BIODIGESTOR,
    }


def _biodigestor_canecas_para_flujo_diario(args):
    kg_dia = _num(args, "kg_estiercol_dia")
    retencion = _num(args, "retencion_dias")
    resultado = {
        "canecas_piloto": bio.canecas_para_flujo_diario(kg_dia, retencion),
        "kg_estiercol_dia": kg_dia,
        "retencion_dias": retencion,
        "fuente": FUENTE_BIODIGESTOR,
        "advertencia": ADVERTENCIA_BIODIGESTOR,
    }
    if not bio.RETENCION_DIAS_MIN <= retencion <= bio.RETENCION_DIAS_MAX:
        resultado["nota"] = (
            "La retención pedida está fuera del rango documentado del "
            f"piloto ({bio.RETENCION_DIAS_MIN}-{bio.RETENCION_DIAS_MAX} "
            "días); el cálculo es solo aritmético de planificación."
        )
    return resultado


def _sondeo_resumen(args):
    severidades = args.get("severidades", [])
    if not isinstance(severidades, list) or any(
        isinstance(v, bool) or not isinstance(v, (int, float))
        for v in severidades
    ):
        raise ValueError("'severidades' debe ser una lista de números (%).")
    resumen = sondeo.resumen_sondeo(
        _num(args, "frutos_brocados"),
        _num(args, "frutos_totales"),
        _num(args, "hojas_con_roya"),
        _num(args, "hojas_totales"),
        severidades,
    )
    return {**resumen, "fuente": FUENTE_SONDEO,
            "advertencia": ADVERTENCIA_SONDEO}


def _esquema(propiedades, requeridos):
    return {
        "type": "object",
        "properties": propiedades,
        "required": requeridos,
        "additionalProperties": False,
    }


def _n(descripcion):
    return {"type": "number", "description": descripcion}


TOOLS = [
    {
        "name": "humicos_predefinidos",
        "description": (
            "Rangos predefinidos de dosis de ácidos húmicos del libro "
            "(DOI 10.5281/zenodo.24703631, cap. 7): café y plátano en "
            "vivero, aguacate Hass en vivero, drench, foliar y suelo."
        ),
        "inputSchema": _esquema({}, []),
        "funcion": _humicos_predefinidos,
    },
    {
        "name": "humicos_producto_para_tanque",
        "description": "Mililitros de producto húmico para un tanque a la dosis dada (mL/L).",
        "inputSchema": _esquema(
            {"dosis_ml_por_litro": _n("Dosis en mL de producto por litro de agua."),
             "litros_tanque": _n("Volumen del tanque en litros.")},
            ["dosis_ml_por_litro", "litros_tanque"],
        ),
        "funcion": _humicos_producto_para_tanque,
    },
    {
        "name": "humicos_mezcla_para_plantas",
        "description": (
            "Litros de mezcla y mL de producto para aplicar un volumen "
            "fijo por planta (ej. café vivero: 1000 plantas x 50 mL a "
            "10 mL/L = 50 L de mezcla y 500 mL de producto)."
        ),
        "inputSchema": _esquema(
            {"num_plantas": _n("Número de plantas."),
             "ml_por_planta": _n("Mililitros de mezcla por planta."),
             "dosis_ml_por_litro": _n("Dosis en mL de producto por litro.")},
            ["num_plantas", "ml_por_planta", "dosis_ml_por_litro"],
        ),
        "funcion": _humicos_mezcla_para_plantas,
    },
    {
        "name": "humicos_total_ciclo",
        "description": "Producto húmico total (mL) del ciclo completo de aplicaciones.",
        "inputSchema": _esquema(
            {"ml_producto_por_aplicacion": _n("mL de producto por aplicación."),
             "aplicaciones": _n("Número de aplicaciones del ciclo.")},
            ["ml_producto_por_aplicacion", "aplicaciones"],
        ),
        "funcion": _humicos_total_ciclo,
    },
    {
        "name": "biodigestor_biogas_por_carga",
        "description": (
            "Rango de biogás (m3) y energía de referencia (kWh) de una "
            "carga de estiércol en el piloto de caneca de 200 L "
            "(carga piloto: 68 kg -> 2,72-4,012 m3 por lote)."
        ),
        "inputSchema": _esquema(
            {"kg_estiercol": _n("Kilogramos de estiércol de la carga.")},
            ["kg_estiercol"],
        ),
        "funcion": _biodigestor_biogas_por_carga,
    },
    {
        "name": "biodigestor_canecas_para_flujo_diario",
        "description": (
            "Canecas piloto necesarias para procesar un flujo diario de "
            "estiércol por lotes según los días de retención "
            "(documentado: 15-25 días)."
        ),
        "inputSchema": _esquema(
            {"kg_estiercol_dia": _n("Kilogramos de estiércol por día."),
             "retencion_dias": _n("Días de retención por carga.")},
            ["kg_estiercol_dia", "retencion_dias"],
        ),
        "funcion": _biodigestor_canecas_para_flujo_diario,
    },
    {
        "name": "sondeo_broca_roya_resumen",
        "description": (
            "Broca (%), incidencia de roya (%) y severidad promedio (%) "
            "sobre la muestra contada en campo. Solo calcula; no da "
            "umbrales ni decisiones de manejo."
        ),
        "inputSchema": _esquema(
            {"frutos_brocados": _n("Frutos brocados contados."),
             "frutos_totales": _n("Frutos totales contados."),
             "hojas_con_roya": _n("Hojas con roya contadas."),
             "hojas_totales": _n("Hojas totales contadas."),
             "severidades": {
                 "type": "array",
                 "items": {"type": "number"},
                 "description": "Severidad estimada (%) por hoja afectada, opcional.",
             }},
            ["frutos_brocados", "frutos_totales",
             "hojas_con_roya", "hojas_totales"],
        ),
        "funcion": _sondeo_resumen,
    },
]

TOOLS_POR_NOMBRE = {t["name"]: t for t in TOOLS}


def _resultado(id_, resultado):
    return {"jsonrpc": "2.0", "id": id_, "result": resultado}


def _error(id_, codigo, mensaje):
    return {"jsonrpc": "2.0", "id": id_,
            "error": {"code": codigo, "message": mensaje}}


def handle_request(mensaje):
    """Procesa un mensaje JSON-RPC; devuelve la respuesta o None si es notificación."""
    if not isinstance(mensaje, dict):
        return _error(None, -32600, "Solicitud inválida: se esperaba un objeto JSON.")
    metodo = mensaje.get("method")
    id_ = mensaje.get("id")
    params = mensaje.get("params") or {}

    if metodo == "initialize":
        return _resultado(id_, {
            "protocolVersion": params.get("protocolVersion") or "2024-11-05",
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "agro-field-tools", "version": __version__},
            "instructions": (
                "Herramientas de campo verificables de Lucas Mateo "
                "Tabares Franco. Cada respuesta conserva su fuente/DOI "
                "y advertencias; no quite esas advertencias al citar "
                "una cifra."
            ),
        })
    if metodo in ("notifications/initialized", "notifications/cancelled"):
        return None
    if metodo == "ping":
        return _resultado(id_, {})
    if metodo == "tools/list":
        return _resultado(id_, {"tools": [
            {k: t[k] for k in ("name", "description", "inputSchema")}
            for t in TOOLS
        ]})
    if metodo == "tools/call":
        nombre = params.get("name")
        argumentos = params.get("arguments") or {}
        herramienta = TOOLS_POR_NOMBRE.get(nombre)
        if herramienta is None:
            return _error(id_, -32602, f"Herramienta desconocida: {nombre!r}")
        if not isinstance(argumentos, dict):
            return _error(id_, -32602, "'arguments' debe ser un objeto.")
        try:
            datos = herramienta["funcion"](argumentos)
        except (ValueError, TypeError) as exc:
            return _resultado(id_, {
                "content": [{"type": "text", "text": f"Error: {exc}"}],
                "isError": True,
            })
        return _resultado(id_, {
            "content": [{"type": "text",
                         "text": json.dumps(datos, ensure_ascii=False)}],
            "structuredContent": datos,
            "isError": False,
        })
    if id_ is None:
        return None  # notificación desconocida: se ignora
    return _error(id_, -32601, f"Método no encontrado: {metodo!r}")


def main():
    for linea in sys.stdin:
        linea = linea.strip()
        if not linea:
            continue
        try:
            mensaje = json.loads(linea)
        except json.JSONDecodeError:
            respuesta = _error(None, -32700, "Error de análisis JSON.")
        else:
            respuesta = handle_request(mensaje)
        if respuesta is not None:
            sys.stdout.write(json.dumps(respuesta, ensure_ascii=False) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
