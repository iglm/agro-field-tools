<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center"><img src="assets/readme-hero.svg" alt="Agro Field Tools — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/agro-field-tools) [![Pruebas](https://github.com/iglm/agro-field-tools/actions/workflows/pruebas.yml/badge.svg)](https://github.com/iglm/agro-field-tools/actions/workflows/pruebas.yml) [![Last commit](https://img.shields.io/github/last-commit/iglm/agro-field-tools?style=flat-square&color=f59e0b)](https://github.com/iglm/agro-field-tools/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>日本語</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Lucas Mateo Tabares Franco のプロフィール</a></p>

# Agro Field Tools

現場作業のためのシンプルで検証可能なツール：すべての数字はその出典と限度を宣言します。検証された出典のない数字は、パラメータとマークされた合成例で扱います。

<!-- mcp-name: cloud.lucasmateo/agro-field-tools -->

## アーキテクチャの概要

```mermaid
flowchart LR
  A["📚 DOI付きの本 / 出典"] --> B["🧮 追跡可能な計算"]
  C["🌱 農場のデータ"] --> B
  B --> D["⚠️ 限度と警告"]
  D --> E["✅ 現場の決定"]
```

## 含まれるもの

| ツール | 用途 | 裏付け |
|---|---|---|
| フミン酸 | タンク、株、サイクルごとの用量 | DOI付きの本 |
| 樽バイオダイジェスター | パイロットの規模決定 | 講座と本 |
| コーヒーベリーボーラーとさび病 | コーヒーの衛生調査 | 宣言された方法 |
| MCPサーバー | AIのための同じツール | `server.json` |

## ツール

### 1. フミン酸用量計算機
`herramientas/acidos_humicos.py`

タンク用製品、株数による混合量、施用サイクルの合計を計算します。本 *Ácidos húmicos y sustancias húmicas*（DOI [10.5281/zenodo.24703631](https://doi.org/10.5281/zenodo.24703631)）第7章、119–124ページのプリセット範囲：

- 苗床のコーヒー：10 Lに100 mL、1株50 mL、15日ごとに4回施用。
- 苗床のプランテン：25 mL/L、1株50 mL、15日ごとに4回以上施用。
- Hassアボカドは苗床のみ：5–15 mL/L。圃場では本は推奨の根拠を与えません。
- 苗床ドレンチ：3–25 mL/L。一般葉面：0,5–3 mL/L。
- 土壌/ドレンチ液体：サイクルごとに5–20 L/ha、分割施用。

**警告：**これらは本でレビューされた文献の範囲で、製品濃度に依存し、製品間の用量は互換できません。ラベルと濃度を確認し、まず小さい区画で試してください。

### 2. 樽バイオダイジェスター規模決定器
`herramientas/biodigestor_caneca.py`

講座と本 *Producción de biogás en caneca para la finca* の記録されたパイロットの数字：200 L樽に136 L充填（豚糞68 kg + 水68 L、ガス室64 L）、滞留15–25日で1バッチあたりバイオガス2,7–4,0 m³、糞1 kgあたり0,040–0,059 m³、電力参考として1 m³あたり1,25 kWh。

**限度：**バッチ樽は学ぶための教育用適応であり、FAO家庭標準ではありません。滞留は温度に依存し、正確な希釈は新鮮な糞の乾物に応じて調整されます。

### 3. コーヒーのボーラーとさび病調査
`herramientas/sondeo_broca_roya.py`

現場で数えたサンプルについてボーラー（%）、さび病発生率（%）、平均重症度（%）を計算します。例データは**合成**で、計算をテストするために作られました。コーヒー農家の実データは決して公開されません。農学的解釈は区画の文脈と現行の技術推奨に依存します。

## 使用

依存関係なし、Python 3のみ：

```bash
python3 herramientas/acidos_humicos.py
python3 herramientas/biodigestor_caneca.py
python3 herramientas/sondeo_broca_roya.py
python3 -m unittest discover -s pruebas -v
```

## MCPサーバー

3つのツールはMCPサーバーとしても公開されます（stdio、JSON-RPC、依存関係ゼロ、Python ≥ 3.11）。どのMCPクライアント —Claude、VS Code/Copilot、Cursor、その他— もツールとして呼び出せ、各応答に出典/DOIと警告を保持します：

- `humicos_predefinidos`、`humicos_producto_para_tanque`、`humicos_mezcla_para_plantas`、`humicos_total_ciclo`
- `biodigestor_biogas_por_carga`、`biodigestor_canecas_para_flujo_diario`
- `sondeo_broca_roya_resumen`

このリポジトリからのインストール（まだPyPIやMCPレジストリに公開されていません。`server.json` は掲載の下書きです）：

```bash
pip install git+https://github.com/iglm/agro-field-tools
agro-field-tools   # habla MCP por stdin/stdout
```

MCPクライアントでの設定例：

```json
{
  "mcpServers": {
    "agro-field-tools": {
      "command": "agro-field-tools"
    }
  }
}
```

インストールなしで、リポジトリのクローンから：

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

規範ロジックは `src/agro_field_tools/` にあります。`herramientas/` スクリプトはいつもの直接使用のための互換性であり、数字を複製しません。

## 深い知識

これらのツールは実用的な先端です。完全な知識は著者の本と講座にあります：

- ウェブ：[lucasmateo.cloud](https://lucasmateo.cloud)
- ZenodoでDOI付きの本、例えば *Ácidos húmicos y sustancias húmicas*：[10.5281/zenodo.24703631](https://doi.org/10.5281/zenodo.24703631)

## ライセンス

MIT — Lucas Mateo Tabares Franco、2026。[LICENSE](LICENSE) を参照してください。

<!-- ecosistema-lucas-mateo-2026-12-10 -->
## Lucas Mateo Tabares Francoの生態系

これらのツールは **Lucas Mateo Tabares Franco** の公開生態系の一片です：

- [finca-bean-ledger](https://github.com/iglm/finca-bean-ledger) — Finca Cafetera、農場のデジタル帳簿：作業、収穫、販売、在庫、arrobaあたりコスト。
- [lucas-mateo-books-catalog](https://github.com/iglm/lucas-mateo-books-catalog) — 著者の本のオープンでバージョン管理されたカタログ。DOIはZenodoで検証済み。
- [agent-ops-verification](https://github.com/iglm/agent-ops-verification) — AIエージェントの検証と統治ツール。
- 著者のウェブ：[lucasmateo.cloud](https://lucasmateo.cloud)

## 使用と保守

著者は現場で使い、本、講座、ウェブから無料の実用的先端としてリンクされます。掲載、出典付き用量、計算を直す同じミッションで更新されます。検証された出典と宣言された条件なしに数字は変わりません。

## 鉄のルールと新しい数字のテンプレート

このリポジトリは **Lucas Mateo Tabares Franco** の家の鉄のルールに支配されます：証明なしに完了なし（新しい数字はCIで合格するテストと一緒に入ります）。知らなければ、発明する前に相談します（未検証のものは [por verificar] とマークするかパラメータとして扱い、決して推奨としません）。エラーは修正メッセージで最初に認めます。直したものはその日のうちにテストになるため繰り返しません —例えば `NaN` と無限値の拒否はそうして入りました。以前は静かに伝播していました—。ファイルに秘密は決して入れません。ライセンスはMITです。

入る、または変わるすべての数字は例外なくこの固定テンプレートを使います：

```text
Cifra: [valor + unidad + rango si aplica]
Fuente: [libro/curso/método, DOI que resuelve, capítulo y páginas |
         [por verificar] si aún no tiene fuente]
Condiciones: [concentración, etapa, temperatura u otra que la limite]
Límites: [qué NO garantiza y qué debe probar el usuario en lote pequeño]
Prueba: [nombre de la prueba en pruebas/ que la fija y pasa en CI]
```

## 🔀 ワークフロー

この3つの図は、各数字がどこから来るか、ツールが現場でどうステップバイステップ使われるか、宣言された出典なしに数字が変わらないことをどう検証するかを示します。

### 1. アーキテクチャ

ロジックは `src/agro_field_tools/` に一度だけあります。`herramientas/` スクリプトとMCPサーバーは数字を複製せずに公開し、各応答は出典、限度、警告と一緒に旅します。

```mermaid
flowchart LR
  A["📚 DOI付きの本、講座、宣言された方法"] --> B["🧮 src/agro_field_tools の規範ロジック"]
  C["🌱 農場で測ったデータ"] --> B
  D["🧪 マークされた合成例"] --> B
  B --> E["💻 Pythonのツールスクリプト"]
  B --> F["🧩 人工知能のためのMCPサーバー"]
  E --> G["📋 出典と警告付き結果"]
  F --> G
  G --> H["✅ 情報に基づく現場の決定"]
```

### 2. ワークフローとステップバイステップの使用

```mermaid
flowchart TD
  A["1. 作業に応じてツールを選ぶ"] --> B{"何を計算する必要がありますか？"}
  B -->|用量| C["フミン酸：タンク、株、サイクル"]
  B -->|バイオガス| D["樽バイオダイジェスター：充填と樽数"]
  B -->|衛生| E["サンプル上のボーラーとさび病調査"]
  C --> F["2. あなたの農場のデータを集める"]
  D --> F
  E --> F
  F --> G["3. スクリプトを実行するかMCPを呼び出す"]
  G --> H["4. 限度と警告付きで結果を読む"]
  H --> I["5. まず小さい区画で試す"]
  I --> J["6. 調整し技術的判断で適用する"]
```

### 3. 検証と品質

検証された出典と宣言された条件なしに数字は変わりません。出典のないものはパラメータとマークされた合成例で扱い、コーヒー農家の実データでは決して扱いません。

```mermaid
flowchart TD
  A["📥 新しい数字または提案された修正"] --> B{"DOI、章、方法付きの検証された出典がありますか？"}
  B -->|いいえ| X["⚠️ パラメータまたは合成例としてマーク"]
  B -->|はい| C["📝 規範ロジックだけを更新"]
  X --> C
  C --> D["🧪 unittestでテストを実行"]
  D --> E{"テストと合成例は合格しますか？"}
  E -->|いいえ| Y["↩️ 計算の源で直す"]
  Y --> D
  E -->|はい| F["👀 警告、限度、製品ラベルを見直す"]
  F --> G["✅ 出典を引用して公開"]
```

---

*結び（2026-12-13 改訂）：アクティブで、家により保守されています。使い方：「使用」に従ってください。各計算機は用量を適用する前に現場データで検証されます。この README にキー、トークン、プライベートデータはありません。秘密はリポジトリの外、安全な保管庫にあります。著者：Lucas Mateo Tabares Franco。*

<!-- donaciones-lucas-mateo -->
## このプロジェクトを支援する

このプロジェクトはそのライセンスの下で無料かつオープンソースであり、今後もそうあり続けます。役に立つと感じ、Lucas Mateo Tabares Franco の仕事を支援したい場合は、任意の寄付ができます。寄付は使用の条件ではなく、機能やサポートを買うものでもなく、ライセンスを変更するものでもありません。

- **Binance Pay ID（Binance UID）：** `73300140`

<details>
<summary>暗号資産での寄付</summary>

- **USDT（BEP20 / BNB Smart Chain ネットワーク）：** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC（Bitcoin ネットワーク）：** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX（Tron / TRC20 ネットワーク；最低入金 >0.99 TRX）：** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

各資産に示されたネットワークのみを使用してください。別のネットワークで送ると資金を失う可能性があります。
</details>
