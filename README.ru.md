<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center"><img src="assets/readme-hero.svg" alt="Agro Field Tools — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/agro-field-tools) [![Pruebas](https://github.com/iglm/agro-field-tools/actions/workflows/pruebas.yml/badge.svg)](https://github.com/iglm/agro-field-tools/actions/workflows/pruebas.yml) [![Last commit](https://img.shields.io/github/last-commit/iglm/agro-field-tools?style=flat-square&color=f59e0b)](https://github.com/iglm/agro-field-tools/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>Русский</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Профиль Lucas Mateo Tabares Franco</a></p>

# Agro Field Tools

Простые, проверяемые инструменты для полевой работы: каждая цифра объявляет свой источник и свои пределы; если у числа нет проверенного источника, работают с параметрами и помеченными синтетическими примерами.

<!-- mcp-name: cloud.lucasmateo/agro-field-tools -->

## Архитектура с одного взгляда

```mermaid
flowchart LR
  A["📚 Книга / источник с DOI"] --> B["🧮 Прослеживаемый расчёт"]
  C["🌱 Данные фермы"] --> B
  B --> D["⚠️ Пределы и предупреждения"]
  D --> E["✅ Полевое решение"]
```

## Что включено

| Инструмент | Использование | Поддержка |
|---|---|---|
| Гуминовые кислоты | Доза на бак, растение и цикл | Книга с DOI |
| Бочковой биодигестер | Размерение пилота | Курс и книга |
| Кофейный ягодный сверлильщик и ржавчина | Санитарное обследование в кофе | Объявленный метод |
| MCP-сервер | Те же инструменты для ИИ | `server.json` |

## Инструменты

### 1. Калькулятор дозы гуминовых кислот
`herramientas/acidos_humicos.py`

Рассчитывает продукт на бак, смесь по числу растений и итог цикла применений. Предустановленные диапазоны из книги *Ácidos húmicos y sustancias húmicas* (DOI [10.5281/zenodo.24703631](https://doi.org/10.5281/zenodo.24703631)), глава 7, страницы 119–124:

- Кофе в питомнике: 100 mL в 10 L, 50 mL на растение, 4 применения каждые 15 дней.
- Плантейн в питомнике: 25 mL/L, 50 mL на растение, 4 или более применений каждые 15 дней.
- Авокадо Hass только в питомнике: 5–15 mL/L; в поле книга не даёт основы рекомендовать.
- Питомник дренчем: 3–25 mL/L. Общий фолиарный: 0,5–3 mL/L.
- Почва/дренч жидкие: 5–20 L/ha за цикл, дробно.

**Предупреждение:** это диапазоны литературы, рассмотренной в книге, они зависят от концентрации продукта, и дозы между продуктами не взаимозаменяемы. Проверьте этикетку и концентрацию и сначала попробуйте на маленьком участке.

### 2. Размерник бочкового биодигестера
`herramientas/biodigestor_caneca.py`

Числа документированного пилота курса и книги *Producción de biogás en caneca para la finca*: бочка 200 L, загруженная на 136 L (68 kg свиного навоза + 68 L воды, 64 L газовой камеры), выход 2,7–4,0 m³ биогаза на партию с удержанием 15–25 дней, 0,040–0,059 m³ на kg навоза и 1,25 kWh на m³ как электрическая ссылка.

**Пределы:** партийная бочка — дидактическая адаптация для обучения, а не домашний стандарт FAO. Удержание зависит от температуры, а точное разбавление настраивается по сухому веществу свежего навоза.

### 3. Обследование сверлильщика и ржавчины в кофе
`herramientas/sondeo_broca_roya.py`

Рассчитывает сверлильщика (%), заболеваемость ржавчиной (%) и среднюю тяжесть (%) по пробе, подсчитанной в поле. Примерные данные **синтетические**, выдуманные, чтобы протестировать расчёт: настоящие данные кофейных фермеров никогда не публикуются. Агрономическая интерпретация зависит от контекста участка и действующей технической рекомендации.

## Использование

Без зависимостей, только Python 3:

```bash
python3 herramientas/acidos_humicos.py
python3 herramientas/biodigestor_caneca.py
python3 herramientas/sondeo_broca_roya.py
python3 -m unittest discover -s pruebas -v
```

## MCP-сервер

Три инструмента также выставлены как MCP-сервер (stdio, JSON-RPC, ноль зависимостей, Python ≥ 3.11), чтобы любой MCP-клиент —Claude, VS Code/Copilot, Cursor или другой— вызывал их как инструменты, сохраняя источник/DOI и предупреждения в каждом ответе:

- `humicos_predefinidos`, `humicos_producto_para_tanque`, `humicos_mezcla_para_plantas`, `humicos_total_ciclo`
- `biodigestor_biogas_por_carga`, `biodigestor_canecas_para_flujo_diario`
- `sondeo_broca_roya_resumen`

Установка из этого репозитория (ещё не опубликовано на PyPI или в реестре MCP; `server.json` — черновик записи):

```bash
pip install git+https://github.com/iglm/agro-field-tools
agro-field-tools   # habla MCP por stdin/stdout
```

Пример конфигурации в MCP-клиенте:

```json
{
  "mcpServers": {
    "agro-field-tools": {
      "command": "agro-field-tools"
    }
  }
}
```

Без установки, из клона репозитория:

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

Каноническая логика живёт в `src/agro_field_tools/`; скрипты `herramientas/` — совместимость для обычного прямого использования и не дублируют цифры.

## Глубокое знание

Эти инструменты — практический кончик. Полное знание живёт в книгах и курсах автора:

- Веб: [lucasmateo.cloud](https://lucasmateo.cloud)
- Книги с DOI на Zenodo, например *Ácidos húmicos y sustancias húmicas*: [10.5281/zenodo.24703631](https://doi.org/10.5281/zenodo.24703631)

## Лицензия

MIT — Lucas Mateo Tabares Franco, 2026. См. [LICENSE](LICENSE).

<!-- ecosistema-lucas-mateo-2026-12-10 -->
## Экосистема Lucas Mateo Tabares Franco

Эти инструменты — одна часть публичной экосистемы **Lucas Mateo Tabares Franco**:

- [finca-bean-ledger](https://github.com/iglm/finca-bean-ledger) — Finca Cafetera, цифровая книга фермы: работы, сбор, продажи, инвентарь и стоимость на arroba.
- [lucas-mateo-books-catalog](https://github.com/iglm/lucas-mateo-books-catalog) — открытый, версионированный каталог книг автора, с DOI, проверенным на Zenodo.
- [agent-ops-verification](https://github.com/iglm/agent-ops-verification) — инструменты проверки и управления ИИ-агентами.
- Веб автора: [lucasmateo.cloud](https://lucasmateo.cloud)

## Использование и сопровождение

Автор использует их в поле, и они связаны из его книг, курсов и веба как бесплатный практический кончик. Они обновляются в той же миссии, которая исправляет запись, дозу с источником или расчёт: ни одна цифра не меняется без проверенного источника и объявленного условия.

## Железные правила и шаблон новой цифры

Этот репозиторий управляется железными правилами дома **Lucas Mateo Tabares Franco**: без доказательства нет завершённого (каждая новая цифра входит со своим тестом, проходящим в CI); если не знаешь, консультируйся, прежде чем выдумывать (непроверенное помечается [por verificar] или работает как параметр, никогда как рекомендация); ошибка признаётся первой в сообщении об исправлении; исправленное не повторяется, потому что становится тестом в тот же день —так вошёл, например, отказ от значений `NaN` и бесконечных, которые раньше распространялись молча—; и никогда секретов в файлах. Лицензия — MIT.

Каждая цифра, которая входит или меняется, использует этот фиксированный шаблон, без исключения:

```text
Cifra: [valor + unidad + rango si aplica]
Fuente: [libro/curso/método, DOI que resuelve, capítulo y páginas |
         [por verificar] si aún no tiene fuente]
Condiciones: [concentración, etapa, temperatura u otra que la limite]
Límites: [qué NO garantiza y qué debe probar el usuario en lote pequeño]
Prueba: [nombre de la prueba en pruebas/ que la fija y pasa en CI]
```

## 🔀 Рабочие потоки

Эти три диаграммы показывают, откуда выходит каждая цифра, как инструмент используется в поле пошагово и как проверяется, что ни одно число не меняется без объявленного источника.

### 1. Архитектура

Логика живёт только один раз в `src/agro_field_tools/`; скрипты `herramientas/` и MCP-сервер выставляют её, не дублируя цифры, и каждый ответ путешествует со своим источником, пределами и предупреждениями.

```mermaid
flowchart LR
  A["📚 Книга с DOI, курс или объявленный метод"] --> B["🧮 Каноническая логика в src/agro_field_tools"]
  C["🌱 Данные, измеренные на ферме"] --> B
  D["🧪 Помеченные синтетические примеры"] --> B
  B --> E["💻 Скрипты инструментов на Python"]
  B --> F["🧩 MCP-сервер для искусственных интеллектов"]
  E --> G["📋 Результат с источником и предупреждениями"]
  F --> G
  G --> H["✅ Информированное полевое решение"]
```

### 2. Рабочий поток и пошаговое использование

```mermaid
flowchart TD
  A["1. Выбрать инструмент по задаче"] --> B{"Что вам нужно рассчитать?"}
  B -->|Доза| C["Гуминовые кислоты: бак, растения и цикл"]
  B -->|Биогаз| D["Бочковой биодигестер: загрузка и бочки"]
  B -->|Здоровье| E["Обследование сверлильщика и ржавчины по пробе"]
  C --> F["2. Собрать данные вашей фермы"]
  D --> F
  E --> F
  F --> G["3. Запустить скрипт или вызвать MCP"]
  G --> H["4. Прочитать результат с пределами и предупреждениями"]
  H --> I["5. Сначала попробовать на маленьком участке"]
  I --> J["6. Настроить и применить с техническим критерием"]
```

### 3. Проверка и качество

Ни одна цифра не меняется без проверенного источника и объявленного условия; то, у чего нет источника, работает с параметрами и помеченными синтетическими примерами, никогда с настоящими данными кофейных фермеров.

```mermaid
flowchart TD
  A["📥 Новая цифра или предложенное исправление"] --> B{"Есть ли проверенный источник с DOI, главой или методом?"}
  B -->|Нет| X["⚠️ Пометить как параметр или синтетический пример"]
  B -->|Да| C["📝 Обновить только каноническую логику"]
  X --> C
  C --> D["🧪 Запустить тесты с unittest"]
  D --> E{"Проходят ли тесты и синтетический пример?"}
  E -->|Нет| Y["↩️ Исправить у источника расчёта"]
  Y --> D
  E -->|Да| F["👀 Просмотреть предупреждения, пределы и этикетку продукта"]
  F --> G["✅ Опубликовать с цитируемым источником"]
```

---

*Закрытие (ревизия 2026-12-13): активно и поддерживается домом. Использование: следовать «Использованию»; каждый калькулятор валидируется полевым данным, прежде чем применять дозу. Никаких ключей, токенов или частных данных в этом README; секреты живут вне репозитория, в безопасном хранилище. Автор: Lucas Mateo Tabares Franco.*

<!-- donaciones-lucas-mateo -->
## Поддержать этот проект

Этот проект бесплатен и с открытым исходным кодом по своей лицензии, и таким останется. Если он вам полезен и вы хотите поддержать работу Lucas Mateo Tabares Franco, вы можете сделать добровольное пожертвование. Пожертвование не требуется для использования, не покупает функции или поддержку и не меняет лицензию.

- **ID Binance Pay (UID Binance):** `73300140`

<details>
<summary>Пожертвование в криптовалютах</summary>

- **USDT (сеть BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (сеть Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (сеть Tron / TRC20; минимальный депозит >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Используйте только сеть, указанную для каждого актива; отправка по другой сети может привести к потере средств.
</details>
