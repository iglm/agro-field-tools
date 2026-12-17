<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center"><img src="assets/readme-hero.svg" alt="Agro Field Tools — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/agro-field-tools) [![Pruebas](https://github.com/iglm/agro-field-tools/actions/workflows/pruebas.yml/badge.svg)](https://github.com/iglm/agro-field-tools/actions/workflows/pruebas.yml) [![Last commit](https://img.shields.io/github/last-commit/iglm/agro-field-tools?style=flat-square&color=f59e0b)](https://github.com/iglm/agro-field-tools/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>Deutsch</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Profil von Lucas Mateo Tabares Franco</a></p>

# Agro Field Tools

Einfache, verifizierbare Werkzeuge für die Feldarbeit: Jede Zahl erklärt ihre Quelle und ihre Grenzen; wenn eine Zahl keine verifizierte Quelle hat, wird mit Parametern und markierten synthetischen Beispielen gearbeitet.

<!-- mcp-name: cloud.lucasmateo/agro-field-tools -->

## Architektur auf einen Blick

```mermaid
flowchart LR
  A["📚 Buch / Quelle mit DOI"] --> B["🧮 Nachvollziehbare Berechnung"]
  C["🌱 Daten des Hofs"] --> B
  B --> D["⚠️ Grenzen und Warnungen"]
  D --> E["✅ Feldentscheidung"]
```

## Was enthalten ist

| Werkzeug | Nutzung | Rückhalt |
|---|---|---|
| Huminsäuren | Dosis je Tank, Pflanze und Zyklus | Buch mit DOI |
| Fass-Biodigester | Dimensionierung des Piloten | Kurs und Buch |
| Kaffeekirschenkäfer und Rost | Gesundheits-Sondierung in Kaffee | Erklärte Methode |
| MCP-Server | Dieselben Werkzeuge für KI | `server.json` |

## Werkzeuge

### 1. Dosisrechner für Huminsäuren
`herramientas/acidos_humicos.py`

Berechnet Produkt für den Tank, Mischung nach Pflanzenzahl und Gesamt des Anwendungszyklus. Vorgegebene Bereiche aus dem Buch *Ácidos húmicos y sustancias húmicas* (DOI [10.5281/zenodo.24703631](https://doi.org/10.5281/zenodo.24703631)), Kapitel 7, Seiten 119–124:

- Kaffee in der Baumschule: 100 mL in 10 L, 50 mL je Pflanze, 4 Anwendungen alle 15 Tage.
- Kochbanane in der Baumschule: 25 mL/L, 50 mL je Pflanze, 4 oder mehr Anwendungen alle 15 Tage.
- Hass-Avocado nur in der Baumschule: 5–15 mL/L; im Feld gibt das Buch keine Grundlage zu empfehlen.
- Baumschule als Drench: 3–25 mL/L. Allgemein foliar: 0,5–3 mL/L.
- Boden/Drench flüssig: 5–20 L/ha je Zyklus, aufgeteilt.

**Warnung:** Es sind Bereiche der im Buch durchgesehenen Literatur, sie hängen von der Konzentration des Produkts ab und Dosen zwischen Produkten sind nicht austauschbar. Etikett und Konzentration prüfen und zuerst auf einer kleinen Parzelle testen.

### 2. Dimensionierer für Fass-Biodigester
`herramientas/biodigestor_caneca.py`

Zahlen des dokumentierten Piloten aus Kurs und Buch *Producción de biogás en caneca para la finca*: 200-L-Fass, beladen auf 136 L (68 kg Schweinemist + 68 L Wasser, 64 L Gaskammer), Ertrag von 2,7–4,0 m³ Biogas je Charge mit Verweilzeit von 15–25 Tagen, 0,040–0,059 m³ je kg Mist und 1,25 kWh je m³ als elektrische Referenz.

**Grenzen:** Das Chargenfass ist eine didaktische Anpassung zum Lernen, nicht der FAO-Haushaltsstandard. Die Verweilzeit hängt von der Temperatur ab und die genaue Verdünnung wird nach der Trockenmasse des frischen Mists angepasst.

### 3. Sondierung von Kaffeekirschenkäfer und Rost in Kaffee
`herramientas/sondeo_broca_roya.py`

Berechnet Käfer (%), Rostinzidenz (%) und durchschnittlichen Schweregrad (%) über die im Feld gezählte Probe. Die Beispieldaten sind **synthetisch**, erfunden, um die Berechnung zu testen: Echte Daten von Kaffeebauern werden nie veröffentlicht. Die agronomische Interpretation hängt vom Kontext der Parzelle und der geltenden technischen Empfehlung ab.

## Nutzung

Ohne Abhängigkeiten, nur Python 3:

```bash
python3 herramientas/acidos_humicos.py
python3 herramientas/biodigestor_caneca.py
python3 herramientas/sondeo_broca_roya.py
python3 -m unittest discover -s pruebas -v
```

## MCP-Server

Die drei Werkzeuge werden auch als MCP-Server exponiert (stdio, JSON-RPC, null Abhängigkeiten, Python ≥ 3.11), damit jeder MCP-Client —Claude, VS Code/Copilot, Cursor oder ein anderer— sie als Werkzeuge aufruft und dabei Quelle/DOI und Warnungen in jeder Antwort bewahrt:

- `humicos_predefinidos`, `humicos_producto_para_tanque`, `humicos_mezcla_para_plantas`, `humicos_total_ciclo`
- `biodigestor_biogas_por_carga`, `biodigestor_canecas_para_flujo_diario`
- `sondeo_broca_roya_resumen`

Installation aus diesem Repository (noch nicht auf PyPI oder im MCP-Register veröffentlicht; `server.json` ist der Entwurf des Eintrags):

```bash
pip install git+https://github.com/iglm/agro-field-tools
agro-field-tools   # habla MCP por stdin/stdout
```

Beispielkonfiguration in einem MCP-Client:

```json
{
  "mcpServers": {
    "agro-field-tools": {
      "command": "agro-field-tools"
    }
  }
}
```

Ohne Installation, aus einem Klon des Repositorys:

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

Die kanonische Logik lebt in `src/agro_field_tools/`; die Skripte in `herramientas/` sind Kompatibilität für die übliche direkte Nutzung und duplizieren keine Zahlen.

## Tiefes Wissen

Diese Werkzeuge sind die praktische Spitze. Das vollständige Wissen lebt in den Büchern und Kursen des Autors:

- Web: [lucasmateo.cloud](https://lucasmateo.cloud)
- Bücher mit DOI auf Zenodo, zum Beispiel *Ácidos húmicos y sustancias húmicas*: [10.5281/zenodo.24703631](https://doi.org/10.5281/zenodo.24703631)

## Lizenz

MIT — Lucas Mateo Tabares Franco, 2026. Siehe [LICENSE](LICENSE).

<!-- ecosistema-lucas-mateo-2026-12-10 -->
## Ökosystem von Lucas Mateo Tabares Franco

Diese Werkzeuge sind ein Stück des öffentlichen Ökosystems von **Lucas Mateo Tabares Franco**:

- [finca-bean-ledger](https://github.com/iglm/finca-bean-ledger) — Finca Cafetera, das digitale Buch des Hofs: Arbeiten, Ernte, Verkäufe, Inventar und Kosten je Arroba.
- [lucas-mateo-books-catalog](https://github.com/iglm/lucas-mateo-books-catalog) — offener, versionierter Katalog der Bücher des Autors, mit auf Zenodo verifizierter DOI.
- [agent-ops-verification](https://github.com/iglm/agent-ops-verification) — Verifikations- und Governance-Werkzeuge für KI-Agenten.
- Web des Autors: [lucasmateo.cloud](https://lucasmateo.cloud)

## Nutzung und Wartung

Der Autor nutzt sie im Feld und sie werden aus seinen Büchern, Kursen und Web als kostenlose praktische Spitze verlinkt. Sie werden in derselben Mission aktualisiert, die einen Eintrag, eine Dosis mit Quelle oder eine Berechnung korrigiert: Keine Zahl ändert sich ohne verifizierte Quelle und erklärte Bedingung.

## Eiserne Regeln und Vorlage für neue Zahlen

Dieses Repository regiert sich nach den eisernen Regeln des Hauses von **Lucas Mateo Tabares Franco**: Ohne Beweis gibt es kein Abgeschlossen (jede neue Zahl tritt mit ihrem in CI bestehenden Test ein); wenn man es nicht weiß, wird konsultiert, bevor erfunden wird (das Unverifizierte wird [por verificar] markiert oder als Parameter gearbeitet, nie als Empfehlung); der Fehler wird zuerst in der Korrekturbotschaft zugegeben; das Korrigierte wiederholt sich nicht, weil es am selben Tag zum Test wird —so trat zum Beispiel die Ablehnung von `NaN`- und unendlichen Werten ein, die sich vorher leise fortpflanzten—; und niemals Geheimnisse in Dateien. Die Lizenz ist MIT.

Jede Zahl, die eintritt oder sich ändert, nutzt diese feste Vorlage, ohne Ausnahme:

```text
Cifra: [valor + unidad + rango si aplica]
Fuente: [libro/curso/método, DOI que resuelve, capítulo y páginas |
         [por verificar] si aún no tiene fuente]
Condiciones: [concentración, etapa, temperatura u otra que la limite]
Límites: [qué NO garantiza y qué debe probar el usuario en lote pequeño]
Prueba: [nombre de la prueba en pruebas/ que la fija y pasa en CI]
```

## 🔀 Arbeitsabläufe

Diese drei Diagramme zeigen, woher jede Zahl kommt, wie ein Werkzeug im Feld schrittweise genutzt wird und wie geprüft wird, dass sich keine Zahl ohne erklärte Quelle ändert.

### 1. Architektur

Die Logik lebt nur einmal in `src/agro_field_tools/`; die Skripte in `herramientas/` und der MCP-Server exponieren sie, ohne Zahlen zu duplizieren, und jede Antwort reist mit ihrer Quelle, ihren Grenzen und ihren Warnungen.

```mermaid
flowchart LR
  A["📚 Buch mit DOI, Kurs oder erklärte Methode"] --> B["🧮 Kanonische Logik in src/agro_field_tools"]
  C["🌱 Auf dem Hof gemessene Daten"] --> B
  D["🧪 Markierte synthetische Beispiele"] --> B
  B --> E["💻 Werkzeug-Skripte in Python"]
  B --> F["🧩 MCP-Server für künstliche Intelligenzen"]
  E --> G["📋 Ergebnis mit Quelle und Warnungen"]
  F --> G
  G --> H["✅ Informierte Feldentscheidung"]
```

### 2. Arbeitsablauf und schrittweise Nutzung

```mermaid
flowchart TD
  A["1. Werkzeug nach Aufgabe wählen"] --> B{"Was müssen Sie berechnen?"}
  B -->|Dosis| C["Huminsäuren: Tank, Pflanzen und Zyklus"]
  B -->|Biogas| D["Fass-Biodigester: Ladung und Fässer"]
  B -->|Gesundheit| E["Käfer- und Rost-Sondierung über die Probe"]
  C --> F["2. Daten Ihres Hofs sammeln"]
  D --> F
  E --> F
  F --> G["3. Skript ausführen oder MCP aufrufen"]
  G --> H["4. Ergebnis mit Grenzen und Warnungen lesen"]
  H --> I["5. Zuerst auf kleiner Parzelle testen"]
  I --> J["6. Anpassen und mit technischem Kriterium anwenden"]
```

### 3. Verifikation und Qualität

Keine Zahl ändert sich ohne verifizierte Quelle und erklärte Bedingung; was keine Quelle hat, wird mit Parametern und markierten synthetischen Beispielen gearbeitet, nie mit echten Daten von Kaffeebauern.

```mermaid
flowchart TD
  A["📥 Neue Zahl oder vorgeschlagene Korrektur"] --> B{"Hat sie verifizierte Quelle mit DOI, Kapitel oder Methode?"}
  B -->|Nein| X["⚠️ Als Parameter oder synthetisches Beispiel markieren"]
  B -->|Ja| C["📝 Nur die kanonische Logik aktualisieren"]
  X --> C
  C --> D["🧪 Tests mit unittest ausführen"]
  D --> E{"Bestehen die Tests und das synthetische Beispiel?"}
  E -->|Nein| Y["↩️ An der Quelle der Berechnung korrigieren"]
  Y --> D
  E -->|Ja| F["👀 Warnungen, Grenzen und Produktetikett prüfen"]
  F --> G["✅ Mit zitierter Quelle veröffentlichen"]
```

---

*Abschluss (Revision 2026-12-13): aktiv und vom Haus gepflegt. Nutzung: Nutzung folgen; jeder Rechner wird mit dem Felddatum validiert, bevor eine Dosis angewendet wird. Keine Schlüssel, Token oder privaten Daten in diesem README; Geheimnisse leben außerhalb des Repositorys im sicheren Tresor. Autor: Lucas Mateo Tabares Franco.*

<!-- donaciones-lucas-mateo -->
## Dieses Projekt unterstützen

Dieses Projekt ist unter seiner Lizenz kostenlos und Open Source und wird es bleiben. Wenn Sie es nützlich finden und die Arbeit von Lucas Mateo Tabares Franco unterstützen möchten, können Sie freiwillig spenden. Spenden ist keine Voraussetzung für die Nutzung, kauft keine Funktionen oder Unterstützung und ändert die Lizenz nicht.

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>Spende in Kryptowährungen</summary>

- **USDT (Netzwerk BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin-Netzwerk):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron- / TRC20-Netzwerk; Mindesteinzahlung >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Verwenden Sie nur das für jeden Vermögenswert angezeigte Netzwerk; Senden über ein anderes Netzwerk kann zum Verlust der Mittel führen.
</details>
