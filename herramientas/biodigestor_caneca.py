"""Compatibilidad: la lógica vive en src/agro_field_tools/biodigestor_caneca.py.

Este shim conserva el uso directo histórico
(``python3 herramientas/biodigestor_caneca.py`` y los imports de pruebas/) sin
duplicar cifras: importa el módulo canónico del paquete.
"""

import os
import sys

sys.path.insert(
    0, os.path.join(os.path.dirname(__file__), "..", "src")
)

from agro_field_tools.biodigestor_caneca import *  # noqa: F401,F403
from agro_field_tools import biodigestor_caneca as _canonico

# Reexporta también los nombres que no entran por ``import *``.
globals().update(
    {k: v for k, v in vars(_canonico).items() if not k.startswith("__")}
)

if __name__ == "__main__":
    import runpy
    import warnings

    warnings.filterwarnings("ignore", category=RuntimeWarning)
    runpy.run_module("agro_field_tools.biodigestor_caneca", run_name="__main__")
