<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center"><img src="assets/readme-hero.svg" alt="Agro Field Tools — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/agro-field-tools) [![Pruebas](https://github.com/iglm/agro-field-tools/actions/workflows/pruebas.yml/badge.svg)](https://github.com/iglm/agro-field-tools/actions/workflows/pruebas.yml) [![Last commit](https://img.shields.io/github/last-commit/iglm/agro-field-tools?style=flat-square&color=f59e0b)](https://github.com/iglm/agro-field-tools/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>हिन्दी</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Lucas Mateo Tabares Franco की प्रोफ़ाइल</a></p>

# Agro Field Tools

क्षेत्र कार्य के लिए सरल, सत्यापनयोग्य उपकरण: हर आँकड़ा अपना स्रोत और अपनी सीमाएँ घोषित करता है; यदि किसी संख्या का सत्यापित स्रोत नहीं है, तो पैरामीटरों और चिह्नित सिंथेटिक उदाहरणों से काम किया जाता है।

<!-- mcp-name: cloud.lucasmateo/agro-field-tools -->

## एक नज़र में वास्तुकला

```mermaid
flowchart LR
  A["📚 DOI वाली पुस्तक / स्रोत"] --> B["🧮 खोजयोग्य गणना"]
  C["🌱 खेत का डेटा"] --> B
  B --> D["⚠️ सीमाएँ और चेतावनियाँ"]
  D --> E["✅ क्षेत्र निर्णय"]
```

## क्या शामिल है

| उपकरण | उपयोग | समर्थन |
|---|---|---|
| ह्यूमिक एसिड | टैंक, पौधा और चक्र अनुसार खुराक | DOI वाली पुस्तक |
| ड्रम बायोडाइजेस्टर | पायलट का आकार निर्धारण | पाठ्यक्रम और पुस्तक |
| कॉफ़ी बेरी बोरर और रस्ट | कॉफ़ी में स्वच्छता सर्वेक्षण | घोषित विधि |
| MCP सर्वर | AI के लिए वही उपकरण | `server.json` |

## उपकरण

### 1. ह्यूमिक एसिड खुराक कैलकुलेटर
`herramientas/acidos_humicos.py`

टैंक के लिए उत्पाद, पौधों की संख्या अनुसार मिश्रण और अनुप्रयोग चक्र का कुल गणना करता है। पुस्तक *Ácidos húmicos y sustancias húmicas* (DOI [10.5281/zenodo.24703631](https://doi.org/10.5281/zenodo.24703631)), अध्याय 7, पृष्ठ 119–124 के पूर्वनिर्धारित रेंज:

- नर्सरी कॉफ़ी: 10 L में 100 mL, प्रति पौधा 50 mL, हर 15 दिनों में 4 अनुप्रयोग।
- नर्सरी प्लांटेन: 25 mL/L, प्रति पौधा 50 mL, हर 15 दिनों में 4 या अधिक अनुप्रयोग।
- Hass एवोकाडो केवल नर्सरी में: 5–15 mL/L; खेत में पुस्तक सिफ़ारिश का आधार नहीं देती।
- नर्सरी ड्रेंच: 3–25 mL/L। सामान्य पर्णीय: 0,5–3 mL/L।
- मिट्टी/ड्रेंच तरल: प्रति चक्र 5–20 L/ha, विभाजित।

**चेतावनी:** ये पुस्तक में समीक्षित साहित्य के रेंज हैं, उत्पाद सांद्रता पर निर्भर करते हैं और उत्पादों के बीच खुराकें विनिमेय नहीं हैं। लेबल और सांद्रता सत्यापित करें, और पहले छोटे भूखंड पर परीक्षण करें।

### 2. ड्रम बायोडाइजेस्टर आकार निर्धारक
`herramientas/biodigestor_caneca.py`

पाठ्यक्रम और पुस्तक *Producción de biogás en caneca para la finca* के दस्तावेज़ित पायलट के आँकड़े: 200 L ड्रम 136 L तक भरा (68 kg सूअर खाद + 68 L पानी, 64 L गैस कक्ष), 15–25 दिनों के प्रतिधारण के साथ प्रति बैच 2,7–4,0 m³ बायोगैस उपज, प्रति kg खाद 0,040–0,059 m³ और विद्युत संदर्भ के रूप में प्रति m³ 1,25 kWh।

**सीमाएँ:** बैच ड्रम सीखने के लिए शैक्षिक अनुकूलन है, FAO घरेलू मानक नहीं। प्रतिधारण तापमान पर निर्भर करता है और सटीक तनुकरण ताज़ा खाद के शुष्क पदार्थ के अनुसार समायोजित होता है।

### 3. कॉफ़ी बोरर और रस्ट सर्वेक्षण
`herramientas/sondeo_broca_roya.py`

क्षेत्र में गिने गए नमूने पर बोरर (%), रस्ट घटना (%) और औसत गंभीरता (%) गणना करता है। उदाहरण डेटा **सिंथेटिक** हैं, गणना परखने के लिए गढ़े गए: कॉफ़ी किसानों का असली डेटा कभी प्रकाशित नहीं होता। कृषि व्याख्या भूखंड संदर्भ और वर्तमान तकनीकी सिफ़ारिश पर निर्भर करती है।

## उपयोग

निर्भरताओं के बिना, केवल Python 3:

```bash
python3 herramientas/acidos_humicos.py
python3 herramientas/biodigestor_caneca.py
python3 herramientas/sondeo_broca_roya.py
python3 -m unittest discover -s pruebas -v
```

## MCP सर्वर

तीन उपकरण MCP सर्वर के रूप में भी प्रकट होते हैं (stdio, JSON-RPC, शून्य निर्भरताएँ, Python ≥ 3.11) ताकि कोई भी MCP क्लाइंट —Claude, VS Code/Copilot, Cursor या अन्य— उन्हें उपकरणों के रूप में बुला सके, हर प्रतिक्रिया में स्रोत/DOI और चेतावनियाँ बनाए रखते हुए:

- `humicos_predefinidos`, `humicos_producto_para_tanque`, `humicos_mezcla_para_plantas`, `humicos_total_ciclo`
- `biodigestor_biogas_por_carga`, `biodigestor_canecas_para_flujo_diario`
- `sondeo_broca_roya_resumen`

इस रिपॉज़िटरी से स्थापना (अभी PyPI या MCP रजिस्ट्री में प्रकाशित नहीं; `server.json` प्रविष्टि का मसौदा है):

```bash
pip install git+https://github.com/iglm/agro-field-tools
agro-field-tools   # habla MCP por stdin/stdout
```

MCP क्लाइंट में कॉन्फ़िगरेशन उदाहरण:

```json
{
  "mcpServers": {
    "agro-field-tools": {
      "command": "agro-field-tools"
    }
  }
}
```

बिना स्थापित किए, रिपॉज़िटरी क्लोन से:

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

मानक तर्क `src/agro_field_tools/` में रहता है; `herramientas/` स्क्रिप्ट हमेशा के सीधे उपयोग के लिए संगतता हैं और आँकड़े नहीं दोहरातीं।

## गहरा ज्ञान

ये उपकरण व्यावहारिक सिरा हैं। पूर्ण ज्ञान लेखक की पुस्तकों और पाठ्यक्रमों में रहता है:

- वेब: [lucasmateo.cloud](https://lucasmateo.cloud)
- Zenodo पर DOI वाली पुस्तकें, उदाहरण के लिए *Ácidos húmicos y sustancias húmicas*: [10.5281/zenodo.24703631](https://doi.org/10.5281/zenodo.24703631)

## लाइसेंस

MIT — Lucas Mateo Tabares Franco, 2026। [LICENSE](LICENSE) देखें।

<!-- ecosistema-lucas-mateo-2026-12-10 -->
## Lucas Mateo Tabares Franco का पारिस्थितिकी तंत्र

ये उपकरण **Lucas Mateo Tabares Franco** के सार्वजनिक पारिस्थितिकी तंत्र का एक टुकड़ा हैं:

- [finca-bean-ledger](https://github.com/iglm/finca-bean-ledger) — Finca Cafetera, खेत की डिजिटल बही: कार्य, कटाई, बिक्री, सूची और प्रति arroba लागत।
- [lucas-mateo-books-catalog](https://github.com/iglm/lucas-mateo-books-catalog) — लेखक की पुस्तकों की खुली, संस्करणित सूची, Zenodo पर सत्यापित DOI के साथ।
- [agent-ops-verification](https://github.com/iglm/agent-ops-verification) — AI एजेंटों के सत्यापन और शासन उपकरण।
- लेखक की वेब: [lucasmateo.cloud](https://lucasmateo.cloud)

## उपयोग और रखरखाव

लेखक क्षेत्र में उपयोग करता है और ये उसकी पुस्तकों, पाठ्यक्रमों और वेब से मुफ़्त व्यावहारिक सिरे के रूप में जुड़े हैं। ये उसी मिशन में अद्यतन होते हैं जो प्रविष्टि, स्रोत वाली खुराक या गणना सुधारता है: सत्यापित स्रोत और घोषित शर्त के बिना कोई आँकड़ा नहीं बदलता।

## लोहे के नियम और नए आँकड़े का टेम्पलेट

यह रिपॉज़िटरी **Lucas Mateo Tabares Franco** के घर के लोहे के नियमों से शासित है: प्रमाण के बिना पूर्ण नहीं (हर नया आँकड़ा CI में पास होने वाले अपने परीक्षण के साथ प्रवेश करता है); यदि नहीं पता, तो गढ़ने से पहले परामर्श किया जाता है (असत्यापित [por verificar] चिह्नित होता है या पैरामीटर के रूप में काम किया जाता है, कभी सिफ़ारिश के रूप में नहीं); त्रुटि सुधार संदेश में पहले स्वीकारी जाती है; सुधारा हुआ दोहराया नहीं जाता क्योंकि उसी दिन परीक्षण बन जाता है —ऐसे ही, उदाहरण के लिए, `NaN` और अनंत मानों की अस्वीकृति प्रवेश हुई, जो पहले चुपचाप फैलते थे—; और फ़ाइलों में कभी रहस्य नहीं। लाइसेंस MIT है।

प्रवेश करने या बदलने वाला हर आँकड़ा बिना अपवाद यह निश्चित टेम्पलेट उपयोग करता है:

```text
Cifra: [valor + unidad + rango si aplica]
Fuente: [libro/curso/método, DOI que resuelve, capítulo y páginas |
         [por verificar] si aún no tiene fuente]
Condiciones: [concentración, etapa, temperatura u otra que la limite]
Límites: [qué NO garantiza y qué debe probar el usuario en lote pequeño]
Prueba: [nombre de la prueba en pruebas/ que la fija y pasa en CI]
```

## 🔀 कार्यप्रवाह

ये तीन आरेख दिखाते हैं कि हर आँकड़ा कहाँ से निकलता है, उपकरण क्षेत्र में चरण-दर-चरण कैसे उपयोग होता है और घोषित स्रोत के बिना कोई संख्या न बदले यह कैसे सत्यापित होता है।

### 1. वास्तुकला

तर्क केवल एक बार `src/agro_field_tools/` में रहता है; `herramientas/` स्क्रिप्ट और MCP सर्वर आँकड़े दोहराए बिना उसे प्रकट करते हैं, और हर प्रतिक्रिया अपने स्रोत, सीमाओं और चेतावनियों के साथ यात्रा करती है।

```mermaid
flowchart LR
  A["📚 DOI वाली पुस्तक, पाठ्यक्रम या घोषित विधि"] --> B["🧮 src/agro_field_tools में मानक तर्क"]
  C["🌱 खेत में मापा गया डेटा"] --> B
  D["🧪 चिह्नित सिंथेटिक उदाहरण"] --> B
  B --> E["💻 Python में उपकरण स्क्रिप्ट"]
  B --> F["🧩 कृत्रिम बुद्धिमत्ताओं के लिए MCP सर्वर"]
  E --> G["📋 स्रोत और चेतावनियों के साथ परिणाम"]
  F --> G
  G --> H["✅ सूचित क्षेत्र निर्णय"]
```

### 2. कार्यप्रवाह और चरण-दर-चरण उपयोग

```mermaid
flowchart TD
  A["1. कार्य के अनुसार उपकरण चुनें"] --> B{"आपको क्या गणना करनी है?"}
  B -->|खुराक| C["ह्यूमिक एसिड: टैंक, पौधे और चक्र"]
  B -->|बायोगैस| D["ड्रम बायोडाइजेस्टर: भार और ड्रम"]
  B -->|स्वच्छता| E["नमूने पर बोरर और रस्ट सर्वेक्षण"]
  C --> F["2. अपने खेत का डेटा जुटाएँ"]
  D --> F
  E --> F
  F --> G["3. स्क्रिप्ट चलाएँ या MCP बुलाएँ"]
  G --> H["4. सीमाओं और चेतावनियों के साथ परिणाम पढ़ें"]
  H --> I["5. पहले छोटे भूखंड पर परीक्षण करें"]
  I --> J["6. समायोजित करें और तकनीकी मानदंड से लागू करें"]
```

### 3. सत्यापन और गुणवत्ता

सत्यापित स्रोत और घोषित शर्त के बिना कोई आँकड़ा नहीं बदलता; जिसका स्रोत नहीं है वह पैरामीटरों और चिह्नित सिंथेटिक उदाहरणों से काम किया जाता है, कभी कॉफ़ी किसानों के असली डेटा से नहीं।

```mermaid
flowchart TD
  A["📥 नया आँकड़ा या प्रस्तावित सुधार"] --> B{"क्या DOI, अध्याय या विधि के साथ सत्यापित स्रोत है?"}
  B -->|नहीं| X["⚠️ पैरामीटर या सिंथेटिक उदाहरण चिह्नित करें"]
  B -->|हाँ| C["📝 केवल मानक तर्क अद्यतन करें"]
  X --> C
  C --> D["🧪 unittest से परीक्षण चलाएँ"]
  D --> E{"क्या परीक्षण और सिंथेटिक उदाहरण पास होते हैं?"}
  E -->|नहीं| Y["↩️ गणना के स्रोत पर सुधारें"]
  Y --> D
  E -->|हाँ| F["👀 चेतावनियाँ, सीमाएँ और उत्पाद लेबल समीक्षित करें"]
  F --> G["✅ उद्धृत स्रोत के साथ प्रकाशित करें"]
```

---

*समापन (संशोधन 2026-12-13): सक्रिय और घर द्वारा अनुरक्षित। उपयोग: उपयोग का पालन करें; हर कैलकुलेटर खुराक लागू करने से पहले क्षेत्र डेटा से सत्यापित होता है। इस README में कोई कुंजी, टोकन या निजी डेटा नहीं; रहस्य रिपॉज़िटरी के बाहर, सुरक्षित तिजोरी में रहते हैं। लेखक: Lucas Mateo Tabares Franco।*

<!-- donaciones-lucas-mateo -->
## इस परियोजना का समर्थन करें

यह परियोजना अपने लाइसेंस के तहत मुफ़्त और ओपन सोर्स है, और ऐसी ही रहेगी। यदि यह आपको उपयोगी लगे और आप Lucas Mateo Tabares Franco के काम का समर्थन करना चाहें, तो स्वैच्छिक दान कर सकते हैं। दान इसका उपयोग करने की शर्त नहीं है, सुविधाएँ या समर्थन नहीं ख़रीदता और लाइसेंस नहीं बदलता।

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>क्रिप्टोकरेंसी दान</summary>

- **USDT (BEP20 / BNB Smart Chain नेटवर्क):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin नेटवर्क):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron / TRC20 नेटवर्क; न्यूनतम जमा >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

हर परिसंपत्ति के लिए दिखाया गया नेटवर्क ही उपयोग करें; दूसरे नेटवर्क पर भेजने से धन की हानि हो सकती है।
</details>
