"""Pruebas de los cálculos de las tres herramientas.

Ejecutar desde la raíz del repositorio:
    python3 -m unittest discover -s pruebas -v
"""

import os
import sys
import unittest

sys.path.insert(
    0, os.path.join(os.path.dirname(__file__), "..", "herramientas")
)

import acidos_humicos as ah
import biodigestor_caneca as bio
import sondeo_broca_roya as sondeo


class TestAcidosHumicos(unittest.TestCase):
    def test_cafe_vivero_mil_plantas(self):
        cafe = ah.PREDEFINIDOS["cafe_vivero"]
        resultado = ah.mezcla_para_plantas(
            1000, cafe["ml_por_planta"], cafe["dosis_ml_por_litro"]
        )
        self.assertAlmostEqual(resultado["litros_mezcla"], 50.0)
        self.assertAlmostEqual(resultado["ml_producto"], 500.0)
        self.assertAlmostEqual(
            ah.total_ciclo(resultado["ml_producto"], 4), 2000.0
        )

    def test_tanque(self):
        # 100 mL en 10 L: un tanque de 10 L a 10 mL/L lleva 100 mL.
        self.assertAlmostEqual(ah.producto_para_tanque(10.0, 10.0), 100.0)

    def test_negativos_rechazados(self):
        with self.assertRaises(ValueError):
            ah.producto_para_tanque(-1, 10)


class TestBiodigestor(unittest.TestCase):
    def test_carga_piloto(self):
        minimo, maximo = bio.biogas_por_carga(68)
        # 68 x 0,040 = 2,72 y 68 x 0,059 = 4,012 (piloto: 2,7-4,0 m3).
        self.assertAlmostEqual(minimo, 2.72, places=2)
        self.assertAlmostEqual(maximo, 4.012, places=3)

    def test_volumen_util(self):
        self.assertEqual(
            bio.CARGA_ESTIERCOL_KG + bio.CARGA_AGUA_LITROS,
            bio.VOLUMEN_UTIL_LITROS,
        )
        self.assertEqual(
            bio.VOLUMEN_UTIL_LITROS + bio.CAMARA_GAS_LITROS,
            bio.CANECA_LITROS,
        )

    def test_canecas(self):
        # 68 kg/día x 20 días / 68 kg por caneca = 20 canecas.
        self.assertEqual(bio.canecas_para_flujo_diario(68, 20), 20)

    def test_energia(self):
        self.assertAlmostEqual(bio.energia_kwh(4.0), 5.0)


class TestSondeo(unittest.TestCase):
    def test_broca(self):
        self.assertAlmostEqual(sondeo.broca_porcentaje(12, 500), 2.4)

    def test_roya(self):
        self.assertAlmostEqual(
            sondeo.roya_incidencia_porcentaje(45, 300), 15.0
        )
        self.assertAlmostEqual(
            sondeo.roya_severidad_promedio([5, 10, 15, 20]), 12.5
        )

    def test_errores(self):
        with self.assertRaises(ValueError):
            sondeo.broca_porcentaje(1, 0)
        with self.assertRaises(ValueError):
            sondeo.broca_porcentaje(600, 500)


class TestValoresNoFinitos(unittest.TestCase):
    """NaN/inf no son datos de campo: se rechazan, no se propagan."""

    def test_nan_e_inf_rechazados_en_las_tres_herramientas(self):
        nan, inf = float("nan"), float("inf")
        casos = [
            lambda: ah.producto_para_tanque(nan, 10),
            lambda: ah.mezcla_para_plantas(100, 50, inf),
            lambda: ah.total_ciclo(500, nan),
            lambda: bio.biogas_por_carga(inf),
            lambda: bio.energia_kwh(nan),
            lambda: bio.canecas_para_flujo_diario(68, inf),
            lambda: sondeo.broca_porcentaje(nan, 500),
            lambda: sondeo.roya_severidad_promedio([5, nan]),
        ]
        for caso in casos:
            with self.assertRaises(ValueError):
                caso()


if __name__ == "__main__":
    unittest.main()
