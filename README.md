<p align="center"><img src="assets/readme-hero.svg" alt="Agro Field Tools — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/agro-field-tools) [![Pruebas](https://github.com/iglm/agro-field-tools/actions/workflows/pruebas.yml/badge.svg)](https://github.com/iglm/agro-field-tools/actions/workflows/pruebas.yml) [![Last commit](https://img.shields.io/github/last-commit/iglm/agro-field-tools?style=flat-square&color=f59e0b)](https://github.com/iglm/agro-field-tools/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>Español</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Perfil de Lucas Mateo Tabares Franco</a></p>

# Agro Field Tools

Herramientas sencillas y verificables para el trabajo de campo: cada cifra declara su fuente y sus límites; si un número no tiene fuente verificada, se trabaja con parámetros y ejemplos sintéticos marcados.

<!-- mcp-name: cloud.lucasmateo/agro-field-tools -->

## Arquitectura en una mirada

```mermaid
flowchart LR
  A["📚 Libro / fuente con DOI"] --> B["🧮 Cálculo trazable"]
  C["🌱 Datos de la finca"] --> B
  B --> D["⚠️ Límites y advertencias"]
  D --> E["✅ Decisión de campo"]
```

## Qué incluye

| Herramienta | Uso | Respaldo |
|---|---|---|
| Ácidos húmicos | Dosis por tanque, planta y ciclo | Libro con DOI |
| Biodigestor en caneca | Dimensionamiento del piloto | Curso y libro |
| Broca y roya | Sondeo sanitario en café | Método declarado |
| Servidor MCP | Las mismas herramientas para IA | `server.json` |

## Herramientas

### 1. Calculadora de dosis de ácidos húmicos
`herramientas/acidos_humicos.py`

Calcula producto para tanque, mezcla por número de plantas y total del ciclo
de aplicaciones. Rangos predefinidos del libro *Ácidos húmicos y sustancias
húmicas* (DOI [10.5281/zenodo.24703631](https://doi.org/10.5281/zenodo.24703631)),
capítulo 7, páginas 119–124:

- Café en vivero: 100 mL en 10 L, 50 mL por planta, 4 aplicaciones cada 15 días.
- Plátano en vivero: 25 mL/L, 50 mL por planta, 4 o más aplicaciones cada 15 días.
- Aguacate Hass solo en vivero: 5–15 mL/L; en campo el libro no da base para recomendar.
- Vivero en drench: 3–25 mL/L. Foliar general: 0,5–3 mL/L.
- Suelo/drench líquidos: 5–20 L/ha por ciclo, fraccionados.

**Advertencia:** son rangos de la literatura revisada en el libro, dependen de
la concentración del producto y las dosis entre productos no son
intercambiables. Verifique etiqueta y concentración, y pruebe primero en un
lote pequeño.

### 2. Dimensionador de biodigestor en caneca
`herramientas/biodigestor_caneca.py`

Números del piloto documentado del curso y libro *Producción de biogás en
caneca para la finca*: caneca de 200 L cargada a 136 L (68 kg de estiércol
porcino + 68 L de agua, 64 L de cámara de gas), rendimiento de 2,7–4,0 m³ de
biogás por lote con retención de 15–25 días, 0,040–0,059 m³ por kg de
estiércol y 1,25 kWh por m³ como referencia eléctrica.

**Límites:** la caneca por lotes es una adaptación didáctica para aprender,
no el estándar domiciliario FAO. La retención depende de la temperatura y la
dilución exacta se ajusta según la materia seca del estiércol fresco.

### 3. Sondeo de broca y roya en café
`herramientas/sondeo_broca_roya.py`

Calcula broca (%), incidencia de roya (%) y severidad promedio (%) sobre la
muestra contada en campo. Los datos de ejemplo son **sintéticos**, inventados
para probar el cálculo: nunca se publican datos reales de caficultores. La
interpretación agronómica depende del contexto del lote y de la recomendación
técnica vigente.

## Uso

Sin dependencias, solo Python 3:

```bash
python3 herramientas/acidos_humicos.py
python3 herramientas/biodigestor_caneca.py
python3 herramientas/sondeo_broca_roya.py
python3 -m unittest discover -s pruebas -v
```

## Servidor MCP

Las tres herramientas también se exponen como servidor MCP (stdio,
JSON-RPC, cero dependencias, Python ≥ 3.11) para que cualquier cliente
MCP —Claude, VS Code/Copilot, Cursor u otro— las invoque como
herramientas, conservando fuente/DOI y advertencias en cada respuesta:

- `humicos_predefinidos`, `humicos_producto_para_tanque`,
  `humicos_mezcla_para_plantas`, `humicos_total_ciclo`
- `biodigestor_biogas_por_carga`, `biodigestor_canecas_para_flujo_diario`
- `sondeo_broca_roya_resumen`

Instalación desde este repositorio (aún no está publicado en PyPI ni
en el registro MCP; `server.json` es el borrador de la ficha):

```bash
pip install git+https://github.com/iglm/agro-field-tools
agro-field-tools   # habla MCP por stdin/stdout
```

Ejemplo de configuración en un cliente MCP:

```json
{
  "mcpServers": {
    "agro-field-tools": {
      "command": "agro-field-tools"
    }
  }
}
```

Sin instalar, desde un clon del repositorio:

```json
{
  "mcpServers": {
    "agro-field-tools": {
      "command": "python3",
      "args": ["-m", "agro_field_tools"],
      "env": {"PYTHONPATH": "/ruta/al/clon/agro-field-tools/src"}
    }
  }
}
```

La lógica canónica vive en `src/agro_field_tools/`; los scripts de
`herramientas/` son compatibilidad para el uso directo de siempre y
no duplican cifras.

## Conocimiento profundo

Estas herramientas son la punta práctica. El conocimiento completo vive en los
libros y cursos del autor:

- Web: [lucasmateo.cloud](https://lucasmateo.cloud)
- Libros con DOI en Zenodo, por ejemplo *Ácidos húmicos y sustancias húmicas*:
  [10.5281/zenodo.24703631](https://doi.org/10.5281/zenodo.24703631)

## Licencia

MIT — Lucas Mateo Tabares Franco, 2026. Ver [LICENSE](LICENSE).

<!-- ecosistema-lucas-mateo-2026-12-10 -->
## Ecosistema de Lucas Mateo Tabares Franco

Estas herramientas son una pieza del ecosistema público de
**Lucas Mateo Tabares Franco**:

- [finca-bean-ledger](https://github.com/iglm/finca-bean-ledger) — Finca
  Cafetera, el libro digital de la finca: labores, recolección, ventas,
  inventario y costo por arroba.
- [lucas-mateo-books-catalog](https://github.com/iglm/lucas-mateo-books-catalog)
  — catálogo abierto y versionado de los libros del autor, con DOI
  verificado en Zenodo.
- [agent-ops-verification](https://github.com/iglm/agent-ops-verification)
  — herramientas de verificación y gobierno de agentes de IA.
- Web del autor: [lucasmateo.cloud](https://lucasmateo.cloud)

## Uso y mantenimiento

Las usa el autor en campo y se enlazan desde sus libros, cursos y web
como punta práctica gratuita. Se actualizan en la misma misión que corrige
una ficha, una dosis con fuente o un cálculo: ninguna cifra cambia sin
fuente verificada y condición declarada.

## Reglas de hierro y plantilla de cifra nueva

Este repositorio se rige por las reglas de hierro de la casa de
**Lucas Mateo Tabares Franco**: sin prueba no hay completado (toda cifra
nueva entra con su prueba pasando en CI); si no se sabe, se consulta antes
de inventar (lo no verificado se marca [por verificar] o se trabaja como
parámetro, nunca como recomendación); el error se admite primero en el
mensaje de corrección; lo corregido no se repite porque se vuelve prueba
el mismo día —así entraron, por ejemplo, el rechazo de valores `NaN` e
infinitos, que antes se propagaban en silencio—; y jamás secretos en
archivos. La licencia es MIT.

Toda cifra que entre o cambie usa esta plantilla fija, sin excepción:

```text
Cifra: [valor + unidad + rango si aplica]
Fuente: [libro/curso/método, DOI que resuelve, capítulo y páginas |
         [por verificar] si aún no tiene fuente]
Condiciones: [concentración, etapa, temperatura u otra que la limite]
Límites: [qué NO garantiza y qué debe probar el usuario en lote pequeño]
Prueba: [nombre de la prueba en pruebas/ que la fija y pasa en CI]
```

## 🔀 Flujos de trabajo

Estos tres diagramas muestran de dónde sale cada cifra, cómo se usa una
herramienta en campo paso a paso y cómo se verifica que ningún número
cambie sin fuente declarada.

### 1. Arquitectura

La lógica vive una sola vez en `src/agro_field_tools/`; los scripts de
`herramientas/` y el servidor MCP la exponen sin duplicar cifras, y cada
respuesta viaja con su fuente, sus límites y sus advertencias.

```mermaid
flowchart LR
  A["📚 Libro con DOI, curso o método declarado"] --> B["🧮 Lógica canónica en src/agro_field_tools"]
  C["🌱 Datos medidos en la finca"] --> B
  D["🧪 Ejemplos sintéticos marcados"] --> B
  B --> E["💻 Scripts de herramientas en Python"]
  B --> F["🧩 Servidor MCP para inteligencias artificiales"]
  E --> G["📋 Resultado con fuente y advertencias"]
  F --> G
  G --> H["✅ Decisión de campo informada"]
```

### 2. Flujo de trabajo y uso paso a paso

```mermaid
flowchart TD
  A["1. Elegir la herramienta según la tarea"] --> B{"¿Qué necesitas calcular?"}
  B -->|Dosis| C["Ácidos húmicos: tanque, plantas y ciclo"]
  B -->|Biogás| D["Biodigestor en caneca: carga y canecas"]
  B -->|Sanidad| E["Sondeo de broca y roya sobre la muestra"]
  C --> F["2. Reunir los datos de tu finca"]
  D --> F
  E --> F
  F --> G["3. Ejecutar el script o invocar el MCP"]
  G --> H["4. Leer el resultado con límites y advertencias"]
  H --> I["5. Probar primero en un lote pequeño"]
  I --> J["6. Ajustar y aplicar con criterio técnico"]
```

### 3. Verificación y calidad

Ninguna cifra cambia sin fuente verificada y condición declarada; lo que
no tiene fuente se trabaja con parámetros y ejemplos sintéticos marcados,
nunca con datos reales de caficultores.

```mermaid
flowchart TD
  A["📥 Cifra nueva o corrección propuesta"] --> B{"¿Tiene fuente verificada con DOI, capítulo o método?"}
  B -->|No| X["⚠️ Marcar como parámetro o ejemplo sintético"]
  B -->|Sí| C["📝 Actualizar solo la lógica canónica"]
  X --> C
  C --> D["🧪 Ejecutar las pruebas con unittest"]
  D --> E{"¿Pasan las pruebas y el ejemplo sintético?"}
  E -->|No| Y["↩️ Corregir en la fuente del cálculo"]
  Y --> D
  E -->|Sí| F["👀 Revisar advertencias, límites y etiqueta del producto"]
  F --> G["✅ Publicar con la fuente citada"]
```

---

*Cierre (revisión 2026-12-13): activo y en mantenimiento por la casa. Uso: seguir Uso; cada calculadora se valida con el dato de campo antes de aplicar una dosis. Sin claves, tokens ni datos privados en este README; los secretos viven fuera del repositorio, en el almacén seguro. Autor: Lucas Mateo Tabares Franco.*

<!-- donaciones-lucas-mateo -->
## Apoya este proyecto

Este proyecto es gratuito y de código abierto bajo su licencia, y seguirá siéndolo. Si te resulta útil y quieres apoyar el trabajo de Lucas Mateo Tabares Franco, puedes hacer una donación voluntaria. Donar no es requisito para usarlo, no compra funciones ni soporte, y no cambia la licencia.

- **Binance Pay ID (UID de Binance):** `73300140`

<details>
<summary>Donación con criptomonedas</summary>

- **USDT (red BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (red Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (red Tron / TRC20; depósito mínimo >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Usa únicamente la red indicada para cada activo; enviar por otra red puede causar la pérdida de los fondos.
</details>

<!-- donaciones-lucas-mateo -->
## Support this project

This project is free and open source under its license, and it will stay that way. If you find it useful and want to support the work of Lucas Mateo Tabares Franco, you may make a voluntary donation. Donating is not required to use it, does not buy features or support, and does not change the license.

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>Cryptocurrency donation</summary>

- **USDT (BEP20 / BNB Smart Chain network):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin network):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron / TRC20 network; minimum deposit >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Use only the network shown for each asset; sending on another network may cause loss of funds.
</details>
