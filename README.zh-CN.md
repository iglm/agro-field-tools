<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center"><img src="assets/readme-hero.svg" alt="Agro Field Tools — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/agro-field-tools) [![Pruebas](https://github.com/iglm/agro-field-tools/actions/workflows/pruebas.yml/badge.svg)](https://github.com/iglm/agro-field-tools/actions/workflows/pruebas.yml) [![Last commit](https://img.shields.io/github/last-commit/iglm/agro-field-tools?style=flat-square&color=f59e0b)](https://github.com/iglm/agro-field-tools/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>中文简体</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Lucas Mateo Tabares Franco 的个人主页</a></p>

# Agro Field Tools

简单、可验证的田间工作工具：每个数字都声明其来源和限度；如果一个数字没有经验证的来源，就用参数和标记的合成示例来处理。

<!-- mcp-name: cloud.lucasmateo/agro-field-tools -->

## 架构一览

```mermaid
flowchart LR
  A["📚 带 DOI 的书 / 来源"] --> B["🧮 可追溯计算"]
  C["🌱 农场数据"] --> B
  B --> D["⚠️ 限度和警告"]
  D --> E["✅ 田间决定"]
```

## 包含内容

| 工具 | 用途 | 支撑 |
|---|---|---|
| 腐植酸 | 每罐、每株、每周期剂量 | 带 DOI 的书 |
| 桶式沼气池 | 试点规模确定 | 课程和书 |
| 咖啡果小蠹和锈病 | 咖啡卫生调查 | 声明的方法 |
| MCP 服务器 | 供 AI 使用的同一套工具 | `server.json` |

## 工具

### 1. 腐植酸剂量计算器
`herramientas/acidos_humicos.py`

计算罐用产品、按植株数的混合量和施用周期总量。预设范围来自书 *Ácidos húmicos y sustancias húmicas*（DOI [10.5281/zenodo.24703631](https://doi.org/10.5281/zenodo.24703631)），第 7 章，第 119–124 页：

- 苗圃咖啡：10 L 中 100 mL，每株 50 mL，每 15 天施用 4 次。
- 苗圃大蕉：25 mL/L，每株 50 mL，每 15 天施用 4 次或更多。
- Hass 鳄梨仅苗圃：5–15 mL/L；田间该书没有给出推荐依据。
- 苗圃灌根：3–25 mL/L。通用叶面：0,5–3 mL/L。
- 土壤/灌根液体：每周期 5–20 L/ha，分次施用。

**警告：**这些是书中综述文献的范围，取决于产品浓度，不同产品之间的剂量不可互换。核对标签和浓度，先在小地块上试验。

### 2. 桶式沼气池规模确定器
`herramientas/biodigestor_caneca.py`

课程和书 *Producción de biogás en caneca para la finca* 记录的试点数字：200 L 桶装载 136 L（68 kg 猪粪 + 68 L 水，64 L 气室），每批沼气产量 2,7–4,0 m³，停留 15–25 天，每 kg 粪便 0,040–0,059 m³，1,25 kWh/m³ 作为电力参考。

**限度：**批次桶是用于学习的教学改编，不是 FAO 家庭标准。停留取决于温度，确切稀释按新鲜粪便的干物质调整。

### 3. 咖啡果小蠹和锈病调查
`herramientas/sondeo_broca_roya.py`

在田间计数的样本上计算果小蠹（%）、锈病发生率（%）和平均严重度（%）。示例数据是**合成的**，为测试计算而虚构：从不公布咖啡种植者的真实数据。农艺解释取决于地块背景和现行技术建议。

## 使用

无依赖，仅 Python 3：

```bash
python3 herramientas/acidos_humicos.py
python3 herramientas/biodigestor_caneca.py
python3 herramientas/sondeo_broca_roya.py
python3 -m unittest discover -s pruebas -v
```

## MCP 服务器

这三个工具也作为 MCP 服务器暴露（stdio、JSON-RPC、零依赖、Python ≥ 3.11），使任何 MCP 客户端 —Claude、VS Code/Copilot、Cursor 或其他— 都能把它们作为工具调用，每个响应都保留来源/DOI 和警告：

- `humicos_predefinidos`、`humicos_producto_para_tanque`、`humicos_mezcla_para_plantas`、`humicos_total_ciclo`
- `biodigestor_biogas_por_carga`、`biodigestor_canecas_para_flujo_diario`
- `sondeo_broca_roya_resumen`

从本仓库安装（尚未发布到 PyPI 或 MCP 注册表；`server.json` 是条目草稿）：

```bash
pip install git+https://github.com/iglm/agro-field-tools
agro-field-tools   # habla MCP por stdin/stdout
```

MCP 客户端中的配置示例：

```json
{
  "mcpServers": {
    "agro-field-tools": {
      "command": "agro-field-tools"
    }
  }
}
```

不安装，从仓库克隆运行：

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

规范逻辑位于 `src/agro_field_tools/`；`herramientas/` 脚本是为一贯的直接使用保留的兼容层，不重复数字。

## 深层知识

这些工具是实用的尖端。完整的知识在作者的书和课程中：

- 网站：[lucasmateo.cloud](https://lucasmateo.cloud)
- Zenodo 上带 DOI 的书，例如 *Ácidos húmicos y sustancias húmicas*：[10.5281/zenodo.24703631](https://doi.org/10.5281/zenodo.24703631)

## 许可证

MIT — Lucas Mateo Tabares Franco，2026。见 [LICENSE](LICENSE)。

<!-- ecosistema-lucas-mateo-2026-12-10 -->
## Lucas Mateo Tabares Franco 的生态系统

这些工具是 **Lucas Mateo Tabares Franco** 公开生态系统的一块：

- [finca-bean-ledger](https://github.com/iglm/finca-bean-ledger) — Finca Cafetera，农场的数字账本：劳作、收获、销售、库存和每 arroba 成本。
- [lucas-mateo-books-catalog](https://github.com/iglm/lucas-mateo-books-catalog) — 作者书籍的开放、版本化目录，DOI 在 Zenodo 经验证。
- [agent-ops-verification](https://github.com/iglm/agent-ops-verification) — AI 智能体的验证和治理工具。
- 作者网站：[lucasmateo.cloud](https://lucasmateo.cloud)

## 使用与维护

作者在田间使用它们，它们从他的书、课程和网站作为免费的实用尖端被链接。它们在纠正条目、带来源的剂量或计算的同一任务中更新：没有经验证的来源和声明的条件，任何数字都不改变。

## 铁律和新数字模板

本仓库受 **Lucas Mateo Tabares Franco** 本家的铁律管辖：没有证明就没有完成（每个新数字都带着其在 CI 中通过的测试进入）；不知道就先咨询再发明（未验证的标记 [por verificar] 或作为参数处理，永不作为建议）；错误先在纠正消息中承认；纠正过的不再重复，因为它当天就变成测试 —例如 `NaN` 和无穷值的拒绝就是这样进入的，它们以前悄悄传播—；文件中永不放秘密。许可证是 MIT。

每个进入或改变的数字都使用这个固定模板，无一例外：

```text
Cifra: [valor + unidad + rango si aplica]
Fuente: [libro/curso/método, DOI que resuelve, capítulo y páginas |
         [por verificar] si aún no tiene fuente]
Condiciones: [concentración, etapa, temperatura u otra que la limite]
Límites: [qué NO garantiza y qué debe probar el usuario en lote pequeño]
Prueba: [nombre de la prueba en pruebas/ que la fija y pasa en CI]
```

## 🔀 工作流

这三张图展示每个数字从哪里来、工具在田间如何逐步使用，以及如何验证没有数字在没有声明来源的情况下改变。

### 1. 架构

逻辑只存在于 `src/agro_field_tools/` 一处；`herramientas/` 脚本和 MCP 服务器暴露它而不重复数字，每个响应都带着其来源、限度和警告出行。

```mermaid
flowchart LR
  A["📚 带 DOI 的书、课程或声明的方法"] --> B["🧮 src/agro_field_tools 中的规范逻辑"]
  C["🌱 农场测得的数据"] --> B
  D["🧪 标记的合成示例"] --> B
  B --> E["💻 Python 工具脚本"]
  B --> F["🧩 供人工智能的 MCP 服务器"]
  E --> G["📋 带来源和警告的结果"]
  F --> G
  G --> H["✅ 知情的田间决定"]
```

### 2. 工作流与逐步使用

```mermaid
flowchart TD
  A["1. 按任务选择工具"] --> B{"你需要计算什么？"}
  B -->|剂量| C["腐植酸：罐、植株和周期"]
  B -->|沼气| D["桶式沼气池：装载和桶数"]
  B -->|卫生| E["样本上的果小蠹和锈病调查"]
  C --> F["2. 收集你农场的数据"]
  D --> F
  E --> F
  F --> G["3. 运行脚本或调用 MCP"]
  G --> H["4. 读带限度和警告的结果"]
  H --> I["5. 先在小地块上试验"]
  I --> J["6. 调整并以技术判断应用"]
```

### 3. 验证与质量

没有经验证的来源和声明的条件，任何数字都不改变；没有来源的用参数和标记的合成示例处理，永不用咖啡种植者的真实数据。

```mermaid
flowchart TD
  A["📥 新数字或提议的纠正"] --> B{"它有带 DOI、章节或方法的经验证来源吗？"}
  B -->|否| X["⚠️ 标记为参数或合成示例"]
  B -->|是| C["📝 只更新规范逻辑"]
  X --> C
  C --> D["🧪 用 unittest 运行测试"]
  D --> E{"测试和合成示例通过了吗？"}
  E -->|否| Y["↩️ 在计算的源头纠正"]
  Y --> D
  E -->|是| F["👀 审查警告、限度和产品标签"]
  F --> G["✅ 带引用的来源发布"]
```

---

*结语（2026-12-13 修订）：活跃并由本家维护。用法：遵循「使用」；每个计算器在施用剂量之前先用田间数据验证。本 README 中没有密钥、令牌或私有数据；秘密存放在仓库之外的安全保管库中。作者：Lucas Mateo Tabares Franco。*

<!-- donaciones-lucas-mateo -->
## 支持本项目

本项目在其许可证下免费且开源，并将一直如此。如果你觉得它有用，并想支持 Lucas Mateo Tabares Franco 的工作，可以自愿捐赠。捐赠不是使用它的前提，不购买功能或支持，也不改变许可证。

- **Binance Pay ID（Binance UID）：** `73300140`

<details>
<summary>加密货币捐赠</summary>

- **USDT（BEP20 / BNB Smart Chain 网络）：** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC（Bitcoin 网络）：** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX（Tron / TRC20 网络；最低存款 >0.99 TRX）：** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

请只使用每个资产所示的网络；通过其他网络发送可能导致资金损失。
</details>
