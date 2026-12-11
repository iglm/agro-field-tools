"""Pruebas del servidor MCP: handshake, tools/list y tools/call.

Los valores esperados son los mismos de pruebas/test_herramientas.py
(la lógica existente); el servidor solo la envuelve.

Ejecutar desde la raíz del repositorio:
    python3 -m unittest discover -s pruebas -v
"""

import json
import os
import subprocess
import sys
import unittest

RAIZ = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.join(RAIZ, "src"))

from agro_field_tools.server import handle_request  # noqa: E402


def llamar(nombre, argumentos):
    respuesta = handle_request({
        "jsonrpc": "2.0", "id": 99, "method": "tools/call",
        "params": {"name": nombre, "arguments": argumentos},
    })
    return respuesta["result"]


class TestHandshakeYLista(unittest.TestCase):
    def test_initialize(self):
        r = handle_request({
            "jsonrpc": "2.0", "id": 1, "method": "initialize",
            "params": {"protocolVersion": "2024-11-05",
                       "capabilities": {}, "clientInfo": {"name": "test"}},
        })["result"]
        self.assertEqual(r["protocolVersion"], "2024-11-05")
        self.assertEqual(r["serverInfo"]["name"], "agro-field-tools")
        self.assertIn("tools", r["capabilities"])

    def test_notificacion_sin_respuesta(self):
        self.assertIsNone(handle_request(
            {"jsonrpc": "2.0", "method": "notifications/initialized"}))

    def test_tools_list(self):
        r = handle_request({"jsonrpc": "2.0", "id": 2,
                            "method": "tools/list"})["result"]
        nombres = [t["name"] for t in r["tools"]]
        self.assertEqual(nombres, [
            "humicos_predefinidos",
            "humicos_producto_para_tanque",
            "humicos_mezcla_para_plantas",
            "humicos_total_ciclo",
            "biodigestor_biogas_por_carga",
            "biodigestor_canecas_para_flujo_diario",
            "sondeo_broca_roya_resumen",
        ])
        for t in r["tools"]:
            self.assertEqual(t["inputSchema"]["type"], "object")

    def test_metodo_desconocido_y_herramienta_desconocida(self):
        r = handle_request({"jsonrpc": "2.0", "id": 3, "method": "no/existe"})
        self.assertEqual(r["error"]["code"], -32601)
        r = handle_request({"jsonrpc": "2.0", "id": 4, "method": "tools/call",
                            "params": {"name": "no_existe", "arguments": {}}})
        self.assertEqual(r["error"]["code"], -32602)


class TestLlamadasReales(unittest.TestCase):
    def test_humicos_predefinidos_con_doi(self):
        datos = llamar("humicos_predefinidos", {})["structuredContent"]
        cafe = datos["predefinidos"]["cafe_vivero"]
        self.assertEqual(cafe["dosis_ml_por_litro"], 10.0)
        self.assertIn("10.5281/zenodo.24703631", datos["fuente"])
        self.assertIn("NO son intercambiables", datos["advertencia"])

    def test_humicos_tanque(self):
        datos = llamar("humicos_producto_para_tanque",
                       {"dosis_ml_por_litro": 10.0,
                        "litros_tanque": 10.0})["structuredContent"]
        self.assertAlmostEqual(datos["ml_producto"], 100.0)

    def test_humicos_mezcla_y_ciclo(self):
        datos = llamar("humicos_mezcla_para_plantas",
                       {"num_plantas": 1000, "ml_por_planta": 50.0,
                        "dosis_ml_por_litro": 10.0})["structuredContent"]
        self.assertAlmostEqual(datos["litros_mezcla"], 50.0)
        self.assertAlmostEqual(datos["ml_producto"], 500.0)
        ciclo = llamar("humicos_total_ciclo",
                       {"ml_producto_por_aplicacion": 500.0,
                        "aplicaciones": 4})["structuredContent"]
        self.assertAlmostEqual(ciclo["ml_producto_total_ciclo"], 2000.0)

    def test_biodigestor_carga_piloto(self):
        datos = llamar("biodigestor_biogas_por_carga",
                       {"kg_estiercol": 68})["structuredContent"]
        self.assertAlmostEqual(datos["biogas_m3_min"], 2.72, places=2)
        self.assertAlmostEqual(datos["biogas_m3_max"], 4.012, places=3)
        self.assertAlmostEqual(
            datos["energia_kwh_referencia_max"], 5.015, places=3)
        self.assertIn("adaptación didáctica", datos["advertencia"])

    def test_biodigestor_canecas(self):
        datos = llamar("biodigestor_canecas_para_flujo_diario",
                       {"kg_estiercol_dia": 68,
                        "retencion_dias": 20})["structuredContent"]
        self.assertEqual(datos["canecas_piloto"], 20)
        self.assertNotIn("nota", datos)
        fuera = llamar("biodigestor_canecas_para_flujo_diario",
                       {"kg_estiercol_dia": 68,
                        "retencion_dias": 40})["structuredContent"]
        self.assertIn("fuera del rango documentado", fuera["nota"])

    def test_sondeo_sintetico(self):
        datos = llamar("sondeo_broca_roya_resumen",
                       {"frutos_brocados": 12, "frutos_totales": 500,
                        "hojas_con_roya": 45, "hojas_totales": 300,
                        "severidades": [5, 10, 15, 20]})["structuredContent"]
        self.assertAlmostEqual(datos["broca_pct"], 2.4)
        self.assertAlmostEqual(datos["roya_incidencia_pct"], 15.0)
        self.assertAlmostEqual(datos["roya_severidad_promedio_pct"], 12.5)
        self.assertIn("sintéticos", datos["advertencia"])

    def test_errores_de_argumentos(self):
        r = llamar("humicos_producto_para_tanque",
                   {"dosis_ml_por_litro": -1, "litros_tanque": 10})
        self.assertTrue(r["isError"])
        r = llamar("sondeo_broca_roya_resumen",
                   {"frutos_brocados": 600, "frutos_totales": 500,
                    "hojas_con_roya": 0, "hojas_totales": 10})
        self.assertTrue(r["isError"])
        r = llamar("biodigestor_biogas_por_carga", {"kg_estiercol": "68"})
        self.assertTrue(r["isError"])


class TestTransporteStdio(unittest.TestCase):
    def test_handshake_por_subproceso(self):
        mensajes = [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize",
             "params": {"protocolVersion": "2024-11-05",
                        "capabilities": {},
                        "clientInfo": {"name": "test", "version": "0"}}},
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
            {"jsonrpc": "2.0", "id": 3, "method": "tools/call",
             "params": {"name": "sondeo_broca_roya_resumen",
                        "arguments": {"frutos_brocados": 12,
                                      "frutos_totales": 500,
                                      "hojas_con_roya": 45,
                                      "hojas_totales": 300}}},
        ]
        entrada = "\n".join(json.dumps(m) for m in mensajes) + "\n"
        entorno = dict(os.environ,
                       PYTHONPATH=os.path.join(RAIZ, "src"))
        proceso = subprocess.run(
            [sys.executable, "-m", "agro_field_tools"],
            input=entrada, capture_output=True, text=True,
            env=entorno, timeout=30,
        )
        self.assertEqual(proceso.returncode, 0, proceso.stderr)
        respuestas = [json.loads(l) for l in proceso.stdout.splitlines()]
        self.assertEqual([r["id"] for r in respuestas], [1, 2, 3])
        self.assertEqual(
            respuestas[0]["result"]["serverInfo"]["name"],
            "agro-field-tools")
        self.assertEqual(len(respuestas[1]["result"]["tools"]), 7)
        datos = respuestas[2]["result"]["structuredContent"]
        self.assertAlmostEqual(datos["broca_pct"], 2.4)


if __name__ == "__main__":
    unittest.main()
