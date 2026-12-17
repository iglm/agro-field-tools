<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center"><img src="assets/readme-hero.svg" alt="Agro Field Tools — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/agro-field-tools) [![Pruebas](https://github.com/iglm/agro-field-tools/actions/workflows/pruebas.yml/badge.svg)](https://github.com/iglm/agro-field-tools/actions/workflows/pruebas.yml) [![Last commit](https://img.shields.io/github/last-commit/iglm/agro-field-tools?style=flat-square&color=f59e0b)](https://github.com/iglm/agro-field-tools/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>English</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Profile of Lucas Mateo Tabares Franco</a></p>

# Agro Field Tools

Simple, verifiable tools for field work: every figure declares its source and its limits; if a number has no verified source, it is worked with parameters and marked synthetic examples.

<!-- mcp-name: cloud.lucasmateo/agro-field-tools -->

## Architecture at a glance

```mermaid
flowchart LR
  A["📚 Book / source with DOI"] --> B["🧮 Traceable calculation"]
  C["🌱 Farm data"] --> B
  B --> D["⚠️ Limits and warnings"]
  D --> E["✅ Field decision"]
```

## What's included

| Tool | Use | Backing |
|---|---|---|
| Humic acids | Dose per tank, plant and cycle | Book with DOI |
| Drum biodigester | Sizing the pilot | Course and book |
| Coffee berry borer and rust | Sanitary survey in coffee | Declared method |
| MCP server | The same tools for AI | `server.json` |

## Tools

### 1. Humic acid dose calculator
`herramientas/acidos_humicos.py`

Calculates product for the tank, mix by number of plants and total of the application cycle. Preset ranges from the book *Ácidos húmicos y sustancias húmicas* (DOI [10.5281/zenodo.24703631](https://doi.org/10.5281/zenodo.24703631)), chapter 7, pages 119–124:

- Coffee in nursery: 100 mL in 10 L, 50 mL per plant, 4 applications every 15 days.
- Plantain in nursery: 25 mL/L, 50 mL per plant, 4 or more applications every 15 days.
- Hass avocado only in nursery: 5–15 mL/L; in the field the book gives no basis to recommend.
- Nursery drench: 3–25 mL/L. General foliar: 0,5–3 mL/L.
- Soil/drench liquids: 5–20 L/ha per cycle, split.

**Warning:** these are ranges from the literature reviewed in the book; they depend on the product's concentration and doses between products are not interchangeable. Check the label and concentration, and test first on a small lot.

### 2. Drum biodigester sizer
`herramientas/biodigestor_caneca.py`

Numbers from the documented pilot of the course and book *Producción de biogás en caneca para la finca*: 200 L drum loaded to 136 L (68 kg of pig manure + 68 L of water, 64 L of gas chamber), yield of 2,7–4,0 m³ of biogas per batch with retention of 15–25 days, 0,040–0,059 m³ per kg of manure and 1,25 kWh per m³ as an electrical reference.

**Limits:** the batch drum is a didactic adaptation for learning, not the FAO household standard. Retention depends on temperature and the exact dilution is adjusted according to the dry matter of the fresh manure.

### 3. Coffee berry borer and rust survey
`herramientas/sondeo_broca_roya.py`

Calculates borer (%), rust incidence (%) and average severity (%) over the sample counted in the field. The example data are **synthetic**, invented to test the calculation: real coffee-grower data are never published. Agronomic interpretation depends on the lot's context and the current technical recommendation.

## Use

No dependencies, Python 3 only:

```bash
python3 herramientas/acidos_humicos.py
python3 herramientas/biodigestor_caneca.py
python3 herramientas/sondeo_broca_roya.py
python3 -m unittest discover -s pruebas -v
```

## MCP server

The three tools are also exposed as an MCP server (stdio, JSON-RPC, zero dependencies, Python ≥ 3.11) so any MCP client —Claude, VS Code/Copilot, Cursor or another— can invoke them as tools, keeping source/DOI and warnings in every response:

- `humicos_predefinidos`, `humicos_producto_para_tanque`, `humicos_mezcla_para_plantas`, `humicos_total_ciclo`
- `biodigestor_biogas_por_carga`, `biodigestor_canecas_para_flujo_diario`
- `sondeo_broca_roya_resumen`

Installation from this repository (not yet published on PyPI or in the MCP registry; `server.json` is the draft listing):

```bash
pip install git+https://github.com/iglm/agro-field-tools
agro-field-tools   # habla MCP por stdin/stdout
```

Example configuration in an MCP client:

```json
{
  "mcpServers": {
    "agro-field-tools": {
      "command": "agro-field-tools"
    }
  }
}
```

Without installing, from a clone of the repository:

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

The canonical logic lives in `src/agro_field_tools/`; the `herramientas/` scripts are compatibility for the usual direct use and do not duplicate figures.

## Deep knowledge

These tools are the practical tip. The complete knowledge lives in the author's books and courses:

- Web: [lucasmateo.cloud](https://lucasmateo.cloud)
- Books with DOI on Zenodo, for example *Ácidos húmicos y sustancias húmicas*: [10.5281/zenodo.24703631](https://doi.org/10.5281/zenodo.24703631)

## License

MIT — Lucas Mateo Tabares Franco, 2026. See [LICENSE](LICENSE).

<!-- ecosistema-lucas-mateo-2026-12-10 -->
## Ecosystem of Lucas Mateo Tabares Franco

These tools are one piece of the public ecosystem of **Lucas Mateo Tabares Franco**:

- [finca-bean-ledger](https://github.com/iglm/finca-bean-ledger) — Finca Cafetera, the farm's digital book: tasks, harvest, sales, inventory and cost per arroba.
- [lucas-mateo-books-catalog](https://github.com/iglm/lucas-mateo-books-catalog) — open, versioned catalog of the author's books, with DOI verified on Zenodo.
- [agent-ops-verification](https://github.com/iglm/agent-ops-verification) — verification and governance tools for AI agents.
- Author's web: [lucasmateo.cloud](https://lucasmateo.cloud)

## Use and maintenance

The author uses them in the field and they are linked from his books, courses and web as a free practical tip. They are updated in the same mission that corrects a listing, a dose with a source or a calculation: no figure changes without a verified source and a declared condition.

## Iron rules and new-figure template

This repository is governed by the house iron rules of **Lucas Mateo Tabares Franco**: without proof there is no completed (every new figure enters with its test passing in CI); if it is not known, it is consulted before inventing (the unverified is marked [por verificar] or worked as a parameter, never as a recommendation); the error is admitted first in the correction message; what is corrected is not repeated because it becomes a test the same day —that is how, for example, the rejection of `NaN` and infinite values entered, which before propagated in silence—; and never secrets in files. The license is MIT.

Every figure that enters or changes uses this fixed template, without exception:

```text
Cifra: [valor + unidad + rango si aplica]
Fuente: [libro/curso/método, DOI que resuelve, capítulo y páginas |
         [por verificar] si aún no tiene fuente]
Condiciones: [concentración, etapa, temperatura u otra que la limite]
Límites: [qué NO garantiza y qué debe probar el usuario en lote pequeño]
Prueba: [nombre de la prueba en pruebas/ que la fija y pasa en CI]
```

## 🔀 Workflows

These three diagrams show where each figure comes from, how a tool is used in the field step by step, and how it is verified that no number changes without a declared source.

### 1. Architecture

The logic lives only once in `src/agro_field_tools/`; the `herramientas/` scripts and the MCP server expose it without duplicating figures, and every response travels with its source, its limits and its warnings.

```mermaid
flowchart LR
  A["📚 Book with DOI, course or declared method"] --> B["🧮 Canonical logic in src/agro_field_tools"]
  C["🌱 Data measured on the farm"] --> B
  D["🧪 Marked synthetic examples"] --> B
  B --> E["💻 Tool scripts in Python"]
  B --> F["🧩 MCP server for artificial intelligences"]
  E --> G["📋 Result with source and warnings"]
  F --> G
  G --> H["✅ Informed field decision"]
```

### 2. Workflow and step-by-step use

```mermaid
flowchart TD
  A["1. Pick the tool for the task"] --> B{"What do you need to calculate?"}
  B -->|Dose| C["Humic acids: tank, plants and cycle"]
  B -->|Biogas| D["Drum biodigester: load and drums"]
  B -->|Health| E["Borer and rust survey over the sample"]
  C --> F["2. Gather your farm's data"]
  D --> F
  E --> F
  F --> G["3. Run the script or invoke the MCP"]
  G --> H["4. Read the result with limits and warnings"]
  H --> I["5. Test first on a small lot"]
  I --> J["6. Adjust and apply with technical judgment"]
```

### 3. Verification and quality

No figure changes without a verified source and a declared condition; what has no source is worked with parameters and marked synthetic examples, never with real coffee-grower data.

```mermaid
flowchart TD
  A["📥 New figure or proposed correction"] --> B{"Does it have a verified source with DOI, chapter or method?"}
  B -->|No| X["⚠️ Mark as parameter or synthetic example"]
  B -->|Yes| C["📝 Update only the canonical logic"]
  X --> C
  C --> D["🧪 Run the tests with unittest"]
  D --> E{"Do the tests and the synthetic example pass?"}
  E -->|No| Y["↩️ Correct at the calculation's source"]
  Y --> D
  E -->|Yes| F["👀 Review warnings, limits and product label"]
  F --> G["✅ Publish with the source cited"]
```

---

*Closing (review 2026-12-13): active and maintained by the house. Use: follow Use; each calculator is validated with the field datum before applying a dose. No keys, tokens or private data in this README; secrets live outside the repository, in the secure vault. Author: Lucas Mateo Tabares Franco.*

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
