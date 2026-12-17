<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center"><img src="assets/readme-hero.svg" alt="Agro Field Tools — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/agro-field-tools) [![Pruebas](https://github.com/iglm/agro-field-tools/actions/workflows/pruebas.yml/badge.svg)](https://github.com/iglm/agro-field-tools/actions/workflows/pruebas.yml) [![Last commit](https://img.shields.io/github/last-commit/iglm/agro-field-tools?style=flat-square&color=f59e0b)](https://github.com/iglm/agro-field-tools/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>한국어</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Lucas Mateo Tabares Franco의 프로필</a></p>

# Agro Field Tools

현장 작업을 위한 단순하고 검증 가능한 도구: 모든 숫자는 그 출처와 한계를 선언합니다; 검증된 출처가 없는 숫자는 매개변수와 표시된 합성 예제로 다룹니다.

<!-- mcp-name: cloud.lucasmateo/agro-field-tools -->

## 한눈에 보는 아키텍처

```mermaid
flowchart LR
  A["📚 DOI 있는 책 / 출처"] --> B["🧮 추적 가능한 계산"]
  C["🌱 농장 데이터"] --> B
  B --> D["⚠️ 한계와 경고"]
  D --> E["✅ 현장 결정"]
```

## 포함 내용

| 도구 | 사용 | 뒷받침 |
|---|---|---|
| 휴믹산 | 탱크, 식물, 주기별 용량 | DOI 있는 책 |
| 통 바이오다이제스터 | 파일럿 규모 결정 | 강좌와 책 |
| 커피베리보러와 녹병 | 커피 위생 조사 | 선언된 방법 |
| MCP 서버 | AI를 위한 같은 도구 | `server.json` |

## 도구

### 1. 휴믹산 용량 계산기
`herramientas/acidos_humicos.py`

탱크용 제품, 식물 수에 따른 혼합량, 시용 주기 총량을 계산합니다. 책 *Ácidos húmicos y sustancias húmicas*(DOI [10.5281/zenodo.24703631](https://doi.org/10.5281/zenodo.24703631)), 7장, 119–124쪽의 사전 설정 범위:

- 묘포 커피: 10 L에 100 mL, 식물당 50 mL, 15일마다 4회 시용.
- 묘포 플랜테인: 25 mL/L, 식물당 50 mL, 15일마다 4회 이상 시용.
- Hass 아보카도는 묘포에서만: 5–15 mL/L; 밭에서는 책이 추천 근거를 주지 않습니다.
- 묘포 드렌치: 3–25 mL/L. 일반 엽면: 0,5–3 mL/L.
- 토양/드렌치 액체: 주기당 5–20 L/ha, 나누어 시용.

**경고:** 책에서 검토한 문헌의 범위이며 제품 농도에 달려 있고 제품 간 용량은 서로 바꿀 수 없습니다. 라벨과 농도를 확인하고 먼저 작은 구획에서 시험하세요.

### 2. 통 바이오다이제스터 규모 결정기
`herramientas/biodigestor_caneca.py`

강좌와 책 *Producción de biogás en caneca para la finca*에 기록된 파일럿 숫자: 200 L 통에 136 L 충전(돼지 분뇨 68 kg + 물 68 L, 가스실 64 L), 체류 15–25일로 배치당 바이오가스 2,7–4,0 m³, 분뇨 kg당 0,040–0,059 m³, 전력 참고로 m³당 1,25 kWh.

**한계:** 배치 통은 배우기 위한 교육용 적응이며 FAO 가정 표준이 아닙니다. 체류는 온도에 달려 있고 정확한 희석은 신선한 분뇨의 건물에 따라 조정합니다.

### 3. 커피 보러와 녹병 조사
`herramientas/sondeo_broca_roya.py`

현장에서 센 표본에 대해 보러(%), 녹병 발생률(%), 평균 심각도(%)를 계산합니다. 예제 데이터는 **합성**으로 계산을 시험하려고 지어냈습니다: 커피 재배자의 실제 데이터는 결코 공개하지 않습니다. 농학적 해석은 구획 맥락과 현행 기술 추천에 달려 있습니다.

## 사용

의존성 없이 Python 3만:

```bash
python3 herramientas/acidos_humicos.py
python3 herramientas/biodigestor_caneca.py
python3 herramientas/sondeo_broca_roya.py
python3 -m unittest discover -s pruebas -v
```

## MCP 서버

세 도구는 MCP 서버로도 공개됩니다(stdio, JSON-RPC, 의존성 0, Python ≥ 3.11). 어떤 MCP 클라이언트든 —Claude, VS Code/Copilot, Cursor 또는 다른 것— 도구로 호출할 수 있으며 각 응답에 출처/DOI와 경고를 유지합니다:

- `humicos_predefinidos`, `humicos_producto_para_tanque`, `humicos_mezcla_para_plantas`, `humicos_total_ciclo`
- `biodigestor_biogas_por_carga`, `biodigestor_canecas_para_flujo_diario`
- `sondeo_broca_roya_resumen`

이 저장소에서 설치(아직 PyPI나 MCP 레지스트리에 공개되지 않음; `server.json`은 항목 초안):

```bash
pip install git+https://github.com/iglm/agro-field-tools
agro-field-tools   # habla MCP por stdin/stdout
```

MCP 클라이언트 구성 예:

```json
{
  "mcpServers": {
    "agro-field-tools": {
      "command": "agro-field-tools"
    }
  }
}
```

설치 없이 저장소 클론에서:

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

규범 로직은 `src/agro_field_tools/`에 삽니다; `herramientas/` 스크립트는 늘 하던 직접 사용을 위한 호환성이며 숫자를 복제하지 않습니다.

## 깊은 지식

이 도구들은 실용적인 끝입니다. 완전한 지식은 저자의 책과 강좌에 삽니다:

- 웹: [lucasmateo.cloud](https://lucasmateo.cloud)
- Zenodo에서 DOI 있는 책, 예를 들어 *Ácidos húmicos y sustancias húmicas*: [10.5281/zenodo.24703631](https://doi.org/10.5281/zenodo.24703631)

## 라이선스

MIT — Lucas Mateo Tabares Franco, 2026. [LICENSE](LICENSE)를 보세요.

<!-- ecosistema-lucas-mateo-2026-12-10 -->
## Lucas Mateo Tabares Franco의 생태계

이 도구들은 **Lucas Mateo Tabares Franco**의 공개 생태계 한 조각입니다:

- [finca-bean-ledger](https://github.com/iglm/finca-bean-ledger) — Finca Cafetera, 농장의 디지털 장부: 작업, 수확, 판매, 재고, arroba당 비용.
- [lucas-mateo-books-catalog](https://github.com/iglm/lucas-mateo-books-catalog) — 저자 책의 열린 버전 관리 카탈로그, DOI는 Zenodo에서 검증됨.
- [agent-ops-verification](https://github.com/iglm/agent-ops-verification) — AI 에이전트 검증과 거버넌스 도구.
- 저자 웹: [lucasmateo.cloud](https://lucasmateo.cloud)

## 사용과 유지 관리

저자가 현장에서 쓰며 책, 강좌, 웹에서 무료 실용 끝으로 링크됩니다. 항목, 출처 있는 용량, 계산을 고치는 같은 미션에서 업데이트됩니다: 검증된 출처와 선언된 조건 없이는 어떤 숫자도 바뀌지 않습니다.

## 철의 규칙과 새 숫자 템플릿

이 저장소는 **Lucas Mateo Tabares Franco** 집의 철의 규칙을 따릅니다: 증거 없이는 완료 없음(새 숫자는 CI에서 통과하는 테스트와 함께 들어옴); 모르면 지어내기 전에 상담(미검증은 [por verificar]로 표시하거나 매개변수로 다루며 결코 추천으로 삼지 않음); 오류는 수정 메시지에서 먼저 인정; 고친 것은 그날 테스트가 되므로 반복되지 않음 —예를 들어 `NaN`과 무한값 거부가 그렇게 들어왔고, 전에는 조용히 퍼졌습니다—; 파일에 비밀은 결코 없음. 라이선스는 MIT입니다.

들어오거나 바뀌는 모든 숫자는 예외 없이 이 고정 템플릿을 씁니다:

```text
Cifra: [valor + unidad + rango si aplica]
Fuente: [libro/curso/método, DOI que resuelve, capítulo y páginas |
         [por verificar] si aún no tiene fuente]
Condiciones: [concentración, etapa, temperatura u otra que la limite]
Límites: [qué NO garantiza y qué debe probar el usuario en lote pequeño]
Prueba: [nombre de la prueba en pruebas/ que la fija y pasa en CI]
```

## 🔀 워크플로

이 세 다이어그램은 각 숫자가 어디서 오는지, 도구가 현장에서 어떻게 단계별로 쓰이는지, 선언된 출처 없이 숫자가 바뀌지 않음을 어떻게 검증하는지 보여줍니다.

### 1. 아키텍처

로직은 `src/agro_field_tools/`에 한 번만 삽니다; `herramientas/` 스크립트와 MCP 서버는 숫자를 복제하지 않고 공개하며, 각 응답은 출처, 한계, 경고와 함께 여행합니다.

```mermaid
flowchart LR
  A["📚 DOI 있는 책, 강좌 또는 선언된 방법"] --> B["🧮 src/agro_field_tools의 규범 로직"]
  C["🌱 농장에서 잰 데이터"] --> B
  D["🧪 표시된 합성 예제"] --> B
  B --> E["💻 Python 도구 스크립트"]
  B --> F["🧩 인공지능을 위한 MCP 서버"]
  E --> G["📋 출처와 경고 있는 결과"]
  F --> G
  G --> H["✅ 정보를 갖춘 현장 결정"]
```

### 2. 워크플로와 단계별 사용

```mermaid
flowchart TD
  A["1. 작업에 따라 도구 고르기"] --> B{"무엇을 계산해야 합니까?"}
  B -->|용량| C["휴믹산: 탱크, 식물, 주기"]
  B -->|바이오가스| D["통 바이오다이제스터: 충전과 통 수"]
  B -->|위생| E["표본에 대한 보러와 녹병 조사"]
  C --> F["2. 당신 농장 데이터 모으기"]
  D --> F
  E --> F
  F --> G["3. 스크립트 실행하거나 MCP 호출하기"]
  G --> H["4. 한계와 경고와 함께 결과 읽기"]
  H --> I["5. 먼저 작은 구획에서 시험하기"]
  I --> J["6. 조정하고 기술적 판단으로 적용하기"]
```

### 3. 검증과 품질

검증된 출처와 선언된 조건 없이는 어떤 숫자도 바뀌지 않습니다; 출처 없는 것은 매개변수와 표시된 합성 예제로 다루며 커피 재배자의 실제 데이터로는 결코 다루지 않습니다.

```mermaid
flowchart TD
  A["📥 새 숫자 또는 제안된 수정"] --> B{"DOI, 장, 방법이 있는 검증된 출처가 있습니까?"}
  B -->|아니오| X["⚠️ 매개변수나 합성 예제로 표시"]
  B -->|예| C["📝 규범 로직만 업데이트"]
  X --> C
  C --> D["🧪 unittest로 테스트 실행"]
  D --> E{"테스트와 합성 예제가 통과합니까?"}
  E -->|아니오| Y["↩️ 계산의 원천에서 고치기"]
  Y --> D
  E -->|예| F["👀 경고, 한계, 제품 라벨 검토"]
  F --> G["✅ 출처를 인용해 공개"]
```

---

*마무리(2026-12-13 개정): 활성 상태이며 집에서 유지 관리합니다. 사용법: 사용을 따르세요; 각 계산기는 용량을 적용하기 전에 현장 데이터로 검증됩니다. 이 README에는 키, 토큰, 비공개 데이터가 없습니다; 비밀은 저장소 밖, 안전한 보관함에 삽니다. 저자: Lucas Mateo Tabares Franco.*

<!-- donaciones-lucas-mateo -->
## 이 프로젝트 후원하기

이 프로젝트는 그 라이선스 아래 무료이며 오픈 소스이고, 앞으로도 그럴 것입니다. 유용하다고 느끼고 Lucas Mateo Tabares Franco의 일을 후원하고 싶다면 자발적으로 기부할 수 있습니다. 기부는 사용의 요건이 아니며, 기능이나 지원을 사지 않고, 라이선스를 바꾸지 않습니다.

- **Binance Pay ID(Binance UID):** `73300140`

<details>
<summary>암호화폐 기부</summary>

- **USDT(BEP20 / BNB Smart Chain 네트워크):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC(Bitcoin 네트워크):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX(Tron / TRC20 네트워크; 최소 입금 >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

각 자산에 표시된 네트워크만 사용하세요; 다른 네트워크로 보내면 자금을 잃을 수 있습니다.
</details>
