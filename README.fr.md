<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center"><img src="assets/readme-hero.svg" alt="Agro Field Tools — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/agro-field-tools) [![Pruebas](https://github.com/iglm/agro-field-tools/actions/workflows/pruebas.yml/badge.svg)](https://github.com/iglm/agro-field-tools/actions/workflows/pruebas.yml) [![Last commit](https://img.shields.io/github/last-commit/iglm/agro-field-tools?style=flat-square&color=f59e0b)](https://github.com/iglm/agro-field-tools/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>Français</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Profil de Lucas Mateo Tabares Franco</a></p>

# Agro Field Tools

Outils simples et vérifiables pour le travail de terrain : chaque chiffre déclare sa source et ses limites ; si un nombre n'a pas de source vérifiée, on travaille avec des paramètres et des exemples synthétiques marqués.

<!-- mcp-name: cloud.lucasmateo/agro-field-tools -->

## Architecture en un coup d'œil

```mermaid
flowchart LR
  A["📚 Livre / source avec DOI"] --> B["🧮 Calcul traçable"]
  C["🌱 Données de la ferme"] --> B
  B --> D["⚠️ Limites et avertissements"]
  D --> E["✅ Décision de terrain"]
```

## Ce qui est inclus

| Outil | Usage | Appui |
|---|---|---|
| Acides humiques | Dose par cuve, plante et cycle | Livre avec DOI |
| Biodigesteur en fût | Dimensionnement du pilote | Cours et livre |
| Scolyte et rouille | Enquête sanitaire en café | Méthode déclarée |
| Serveur MCP | Les mêmes outils pour l'IA | `server.json` |

## Outils

### 1. Calculateur de dose d'acides humiques
`herramientas/acidos_humicos.py`

Calcule le produit pour la cuve, le mélange par nombre de plantes et le total du cycle d'applications. Plages prédéfinies du livre *Ácidos húmicos y sustancias húmicas* (DOI [10.5281/zenodo.24703631](https://doi.org/10.5281/zenodo.24703631)), chapitre 7, pages 119–124 :

- Café en pépinière : 100 mL dans 10 L, 50 mL par plante, 4 applications tous les 15 jours.
- Plantain en pépinière : 25 mL/L, 50 mL par plante, 4 applications ou plus tous les 15 jours.
- Avocat Hass seulement en pépinière : 5–15 mL/L ; au champ le livre ne donne pas de base pour recommander.
- Pépinière en drench : 3–25 mL/L. Foliaire général : 0,5–3 mL/L.
- Sol/drench liquides : 5–20 L/ha par cycle, fractionnés.

**Avertissement :** ce sont des plages de la littérature révisée dans le livre, elles dépendent de la concentration du produit et les doses entre produits ne sont pas interchangeables. Vérifiez l'étiquette et la concentration, et essayez d'abord sur un petit lot.

### 2. Dimensionneur de biodigesteur en fût
`herramientas/biodigestor_caneca.py`

Chiffres du pilote documenté du cours et livre *Producción de biogás en caneca para la finca* : fût de 200 L chargé à 136 L (68 kg de fumier porcin + 68 L d'eau, 64 L de chambre de gaz), rendement de 2,7–4,0 m³ de biogaz par lot avec rétention de 15–25 jours, 0,040–0,059 m³ par kg de fumier et 1,25 kWh par m³ comme référence électrique.

**Limites :** le fût par lots est une adaptation didactique pour apprendre, pas le standard domestique FAO. La rétention dépend de la température et la dilution exacte s'ajuste selon la matière sèche du fumier frais.

### 3. Enquête scolyte et rouille en café
`herramientas/sondeo_broca_roya.py`

Calcule le scolyte (%), l'incidence de rouille (%) et la sévérité moyenne (%) sur l'échantillon compté au champ. Les données d'exemple sont **synthétiques**, inventées pour tester le calcul : on ne publie jamais de données réelles de caféiculteurs. L'interprétation agronomique dépend du contexte du lot et de la recommandation technique en vigueur.

## Usage

Sans dépendances, Python 3 seulement :

```bash
python3 herramientas/acidos_humicos.py
python3 herramientas/biodigestor_caneca.py
python3 herramientas/sondeo_broca_roya.py
python3 -m unittest discover -s pruebas -v
```

## Serveur MCP

Les trois outils s'exposent aussi comme serveur MCP (stdio, JSON-RPC, zéro dépendance, Python ≥ 3.11) pour que tout client MCP —Claude, VS Code/Copilot, Cursor ou autre— les invoque comme outils, en conservant source/DOI et avertissements dans chaque réponse :

- `humicos_predefinidos`, `humicos_producto_para_tanque`, `humicos_mezcla_para_plantas`, `humicos_total_ciclo`
- `biodigestor_biogas_por_carga`, `biodigestor_canecas_para_flujo_diario`
- `sondeo_broca_roya_resumen`

Installation depuis ce dépôt (pas encore publié sur PyPI ni dans le registre MCP ; `server.json` est le brouillon de la fiche) :

```bash
pip install git+https://github.com/iglm/agro-field-tools
agro-field-tools   # habla MCP por stdin/stdout
```

Exemple de configuration dans un client MCP :

```json
{
  "mcpServers": {
    "agro-field-tools": {
      "command": "agro-field-tools"
    }
  }
}
```

Sans installer, depuis un clone du dépôt :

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

La logique canonique vit dans `src/agro_field_tools/` ; les scripts de `herramientas/` sont une compatibilité pour l'usage direct de toujours et ne dupliquent pas les chiffres.

## Connaissance profonde

Ces outils sont la pointe pratique. La connaissance complète vit dans les livres et cours de l'auteur :

- Web : [lucasmateo.cloud](https://lucasmateo.cloud)
- Livres avec DOI sur Zenodo, par exemple *Ácidos húmicos y sustancias húmicas* : [10.5281/zenodo.24703631](https://doi.org/10.5281/zenodo.24703631)

## Licence

MIT — Lucas Mateo Tabares Franco, 2026. Voir [LICENSE](LICENSE).

<!-- ecosistema-lucas-mateo-2026-12-10 -->
## Écosystème de Lucas Mateo Tabares Franco

Ces outils sont une pièce de l'écosystème public de **Lucas Mateo Tabares Franco** :

- [finca-bean-ledger](https://github.com/iglm/finca-bean-ledger) — Finca Cafetera, le livre numérique de la ferme : tâches, récolte, ventes, inventaire et coût par arroba.
- [lucas-mateo-books-catalog](https://github.com/iglm/lucas-mateo-books-catalog) — catalogue ouvert et versionné des livres de l'auteur, avec DOI vérifié sur Zenodo.
- [agent-ops-verification](https://github.com/iglm/agent-ops-verification) — outils de vérification et de gouvernance d'agents d'IA.
- Web de l'auteur : [lucasmateo.cloud](https://lucasmateo.cloud)

## Usage et maintenance

L'auteur les utilise au champ et ils sont liés depuis ses livres, cours et web comme pointe pratique gratuite. Ils se mettent à jour dans la même mission qui corrige une fiche, une dose avec source ou un calcul : aucun chiffre ne change sans source vérifiée et condition déclarée.

## Règles de fer et modèle de nouveau chiffre

Ce dépôt se régit par les règles de fer de la maison de **Lucas Mateo Tabares Franco** : sans preuve il n'y a pas de terminé (tout nouveau chiffre entre avec son test qui passe en CI) ; si on ne sait pas, on consulte avant d'inventer (le non vérifié se marque [por verificar] ou se travaille comme paramètre, jamais comme recommandation) ; l'erreur s'admet d'abord dans le message de correction ; ce qui est corrigé ne se répète pas parce qu'il devient test le même jour —ainsi sont entrés, par exemple, le rejet des valeurs `NaN` et infinies, qui avant se propageaient en silence— ; et jamais de secrets dans les fichiers. La licence est MIT.

Tout chiffre qui entre ou change utilise ce modèle fixe, sans exception :

```text
Cifra: [valor + unidad + rango si aplica]
Fuente: [libro/curso/método, DOI que resuelve, capítulo y páginas |
         [por verificar] si aún no tiene fuente]
Condiciones: [concentración, etapa, temperatura u otra que la limite]
Límites: [qué NO garantiza y qué debe probar el usuario en lote pequeño]
Prueba: [nombre de la prueba en pruebas/ que la fija y pasa en CI]
```

## 🔀 Flux de travail

Ces trois diagrammes montrent d'où sort chaque chiffre, comment un outil s'utilise au champ pas à pas et comment on vérifie qu'aucun nombre ne change sans source déclarée.

### 1. Architecture

La logique vit une seule fois dans `src/agro_field_tools/` ; les scripts de `herramientas/` et le serveur MCP l'exposent sans dupliquer les chiffres, et chaque réponse voyage avec sa source, ses limites et ses avertissements.

```mermaid
flowchart LR
  A["📚 Livre avec DOI, cours ou méthode déclarée"] --> B["🧮 Logique canonique dans src/agro_field_tools"]
  C["🌱 Données mesurées à la ferme"] --> B
  D["🧪 Exemples synthétiques marqués"] --> B
  B --> E["💻 Scripts d'outils en Python"]
  B --> F["🧩 Serveur MCP pour intelligences artificielles"]
  E --> G["📋 Résultat avec source et avertissements"]
  F --> G
  G --> H["✅ Décision de terrain informée"]
```

### 2. Flux de travail et usage pas à pas

```mermaid
flowchart TD
  A["1. Choisir l'outil selon la tâche"] --> B{"Que devez-vous calculer ?"}
  B -->|Dose| C["Acides humiques : cuve, plantes et cycle"]
  B -->|Biogaz| D["Biodigesteur en fût : charge et fûts"]
  B -->|Santé| E["Enquête scolyte et rouille sur l'échantillon"]
  C --> F["2. Réunir les données de votre ferme"]
  D --> F
  E --> F
  F --> G["3. Exécuter le script ou invoquer le MCP"]
  G --> H["4. Lire le résultat avec limites et avertissements"]
  H --> I["5. Essayer d'abord sur un petit lot"]
  I --> J["6. Ajuster et appliquer avec critère technique"]
```

### 3. Vérification et qualité

Aucun chiffre ne change sans source vérifiée et condition déclarée ; ce qui n'a pas de source se travaille avec des paramètres et des exemples synthétiques marqués, jamais avec des données réelles de caféiculteurs.

```mermaid
flowchart TD
  A["📥 Nouveau chiffre ou correction proposée"] --> B{"A-t-il une source vérifiée avec DOI, chapitre ou méthode ?"}
  B -->|Non| X["⚠️ Marquer comme paramètre ou exemple synthétique"]
  B -->|Oui| C["📝 Mettre à jour seulement la logique canonique"]
  X --> C
  C --> D["🧪 Exécuter les tests avec unittest"]
  D --> E{"Les tests et l'exemple synthétique passent-ils ?"}
  E -->|Non| Y["↩️ Corriger à la source du calcul"]
  Y --> D
  E -->|Oui| F["👀 Réviser avertissements, limites et étiquette du produit"]
  F --> G["✅ Publier avec la source citée"]
```

---

*Clôture (révision 2026-12-13) : actif et maintenu par la maison. Usage : suivre Usage ; chaque calculateur se valide avec la donnée de terrain avant d'appliquer une dose. Aucune clé, aucun jeton ni donnée privée dans ce README ; les secrets vivent hors du dépôt, dans le coffre sécurisé. Auteur : Lucas Mateo Tabares Franco.*

<!-- donaciones-lucas-mateo -->
## Soutenir ce projet

Ce projet est gratuit et open source sous sa licence, et il le restera. Si vous le trouvez utile et souhaitez soutenir le travail de Lucas Mateo Tabares Franco, vous pouvez faire un don volontaire. Donner n'est pas requis pour l'utiliser, n'achète ni fonctions ni support et ne change pas la licence.

- **ID Binance Pay (UID Binance) :** `73300140`

<details>
<summary>Don en cryptomonnaies</summary>

- **USDT (réseau BEP20 / BNB Smart Chain) :** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (réseau Bitcoin) :** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (réseau Tron / TRC20 ; dépôt minimum >0.99 TRX) :** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Utilisez uniquement le réseau indiqué pour chaque actif ; envoyer sur un autre réseau peut entraîner la perte des fonds.
</details>
