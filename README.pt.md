<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center"><img src="assets/readme-hero.svg" alt="Agro Field Tools — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/agro-field-tools) [![Pruebas](https://github.com/iglm/agro-field-tools/actions/workflows/pruebas.yml/badge.svg)](https://github.com/iglm/agro-field-tools/actions/workflows/pruebas.yml) [![Last commit](https://img.shields.io/github/last-commit/iglm/agro-field-tools?style=flat-square&color=f59e0b)](https://github.com/iglm/agro-field-tools/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>Português</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Perfil de Lucas Mateo Tabares Franco</a></p>

# Agro Field Tools

Ferramentas simples e verificáveis para o trabalho de campo: cada número declara sua fonte e seus limites; se um número não tem fonte verificada, trabalha-se com parâmetros e exemplos sintéticos marcados.

<!-- mcp-name: cloud.lucasmateo/agro-field-tools -->

## Arquitetura num olhar

```mermaid
flowchart LR
  A["📚 Livro / fonte com DOI"] --> B["🧮 Cálculo rastreável"]
  C["🌱 Dados da fazenda"] --> B
  B --> D["⚠️ Limites e advertências"]
  D --> E["✅ Decisão de campo"]
```

## O que inclui

| Ferramenta | Uso | Respaldo |
|---|---|---|
| Ácidos húmicos | Dose por tanque, planta e ciclo | Livro com DOI |
| Biodigestor em tambor | Dimensionamento do piloto | Curso e livro |
| Broca e ferrugem | Levantamento sanitário em café | Método declarado |
| Servidor MCP | As mesmas ferramentas para IA | `server.json` |

## Ferramentas

### 1. Calculadora de dose de ácidos húmicos
`herramientas/acidos_humicos.py`

Calcula produto para o tanque, mistura por número de plantas e total do ciclo de aplicações. Faixas predefinidas do livro *Ácidos húmicos y sustancias húmicas* (DOI [10.5281/zenodo.24703631](https://doi.org/10.5281/zenodo.24703631)), capítulo 7, páginas 119–124:

- Café em viveiro: 100 mL em 10 L, 50 mL por planta, 4 aplicações a cada 15 dias.
- Banana-da-terra em viveiro: 25 mL/L, 50 mL por planta, 4 ou mais aplicações a cada 15 dias.
- Abacate Hass só em viveiro: 5–15 mL/L; em campo o livro não dá base para recomendar.
- Viveiro em drench: 3–25 mL/L. Foliar geral: 0,5–3 mL/L.
- Solo/drench líquidos: 5–20 L/ha por ciclo, fracionados.

**Advertência:** são faixas da literatura revisada no livro, dependem da concentração do produto e as doses entre produtos não são intercambiáveis. Verifique rótulo e concentração, e prove primeiro num lote pequeno.

### 2. Dimensionador de biodigestor em tambor
`herramientas/biodigestor_caneca.py`

Números do piloto documentado do curso e livro *Producción de biogás en caneca para la finca*: tambor de 200 L carregado a 136 L (68 kg de esterco suíno + 68 L de água, 64 L de câmara de gás), rendimento de 2,7–4,0 m³ de biogás por lote com retenção de 15–25 dias, 0,040–0,059 m³ por kg de esterco e 1,25 kWh por m³ como referência elétrica.

**Limites:** o tambor por lotes é uma adaptação didática para aprender, não o padrão domiciliar FAO. A retenção depende da temperatura e a diluição exata se ajusta segundo a matéria seca do esterco fresco.

### 3. Levantamento de broca e ferrugem em café
`herramientas/sondeo_broca_roya.py`

Calcula broca (%), incidência de ferrugem (%) e severidade média (%) sobre a amostra contada em campo. Os dados de exemplo são **sintéticos**, inventados para provar o cálculo: nunca se publicam dados reais de cafeicultores. A interpretação agronômica depende do contexto do lote e da recomendação técnica vigente.

## Uso

Sem dependências, só Python 3:

```bash
python3 herramientas/acidos_humicos.py
python3 herramientas/biodigestor_caneca.py
python3 herramientas/sondeo_broca_roya.py
python3 -m unittest discover -s pruebas -v
```

## Servidor MCP

As três ferramentas também se expõem como servidor MCP (stdio, JSON-RPC, zero dependências, Python ≥ 3.11) para que qualquer cliente MCP —Claude, VS Code/Copilot, Cursor ou outro— as invoque como ferramentas, conservando fonte/DOI e advertências em cada resposta:

- `humicos_predefinidos`, `humicos_producto_para_tanque`, `humicos_mezcla_para_plantas`, `humicos_total_ciclo`
- `biodigestor_biogas_por_carga`, `biodigestor_canecas_para_flujo_diario`
- `sondeo_broca_roya_resumen`

Instalação a partir deste repositório (ainda não está publicado no PyPI nem no registro MCP; `server.json` é o rascunho da ficha):

```bash
pip install git+https://github.com/iglm/agro-field-tools
agro-field-tools   # habla MCP por stdin/stdout
```

Exemplo de configuração num cliente MCP:

```json
{
  "mcpServers": {
    "agro-field-tools": {
      "command": "agro-field-tools"
    }
  }
}
```

Sem instalar, a partir de um clone do repositório:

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

A lógica canônica vive em `src/agro_field_tools/`; os scripts de `herramientas/` são compatibilidade para o uso direto de sempre e não duplicam números.

## Conhecimento profundo

Estas ferramentas são a ponta prática. O conhecimento completo vive nos livros e cursos do autor:

- Web: [lucasmateo.cloud](https://lucasmateo.cloud)
- Livros com DOI no Zenodo, por exemplo *Ácidos húmicos y sustancias húmicas*: [10.5281/zenodo.24703631](https://doi.org/10.5281/zenodo.24703631)

## Licença

MIT — Lucas Mateo Tabares Franco, 2026. Veja [LICENSE](LICENSE).

<!-- ecosistema-lucas-mateo-2026-12-10 -->
## Ecossistema de Lucas Mateo Tabares Franco

Estas ferramentas são uma peça do ecossistema público de **Lucas Mateo Tabares Franco**:

- [finca-bean-ledger](https://github.com/iglm/finca-bean-ledger) — Finca Cafetera, o livro digital da fazenda: labores, colheita, vendas, inventário e custo por arroba.
- [lucas-mateo-books-catalog](https://github.com/iglm/lucas-mateo-books-catalog) — catálogo aberto e versionado dos livros do autor, com DOI verificado no Zenodo.
- [agent-ops-verification](https://github.com/iglm/agent-ops-verification) — ferramentas de verificação e governo de agentes de IA.
- Web do autor: [lucasmateo.cloud](https://lucasmateo.cloud)

## Uso e manutenção

Usa-as o autor em campo e enlazam-se desde seus livros, cursos e web como ponta prática gratuita. Atualizam-se na mesma missão que corrige uma ficha, uma dose com fonte ou um cálculo: nenhum número muda sem fonte verificada e condição declarada.

## Regras de ferro e plantilla de número novo

Este repositório rege-se pelas regras de ferro da casa de **Lucas Mateo Tabares Franco**: sem prova não há completado (todo número novo entra com sua prova passando em CI); se não se sabe, consulta-se antes de inventar (o não verificado marca-se [por verificar] ou trabalha-se como parâmetro, nunca como recomendação); o erro admite-se primeiro na mensagem de correção; o corrigido não se repete porque vira prova no mesmo dia —assim entraram, por exemplo, a recusa de valores `NaN` e infinitos, que antes se propagavam em silêncio—; e jamais segredos em arquivos. A licença é MIT.

Todo número que entre ou mude usa esta plantilla fixa, sem exceção:

```text
Cifra: [valor + unidad + rango si aplica]
Fuente: [libro/curso/método, DOI que resuelve, capítulo y páginas |
         [por verificar] si aún no tiene fuente]
Condiciones: [concentración, etapa, temperatura u otra que la limite]
Límites: [qué NO garantiza y qué debe probar el usuario en lote pequeño]
Prueba: [nombre de la prueba en pruebas/ que la fija y pasa en CI]
```

## 🔀 Fluxos de trabalho

Estes três diagramas mostram de onde sai cada número, como se usa uma ferramenta em campo passo a passo e como se verifica que nenhum número mude sem fonte declarada.

### 1. Arquitetura

A lógica vive uma só vez em `src/agro_field_tools/`; os scripts de `herramientas/` e o servidor MCP a expõem sem duplicar números, e cada resposta viaja com sua fonte, seus limites e suas advertências.

```mermaid
flowchart LR
  A["📚 Livro com DOI, curso ou método declarado"] --> B["🧮 Lógica canônica em src/agro_field_tools"]
  C["🌱 Dados medidos na fazenda"] --> B
  D["🧪 Exemplos sintéticos marcados"] --> B
  B --> E["💻 Scripts de ferramentas em Python"]
  B --> F["🧩 Servidor MCP para inteligências artificiais"]
  E --> G["📋 Resultado com fonte e advertências"]
  F --> G
  G --> H["✅ Decisão de campo informada"]
```

### 2. Fluxo de trabalho e uso passo a passo

```mermaid
flowchart TD
  A["1. Escolher a ferramenta segundo a tarefa"] --> B{"O que você precisa calcular?"}
  B -->|Dose| C["Ácidos húmicos: tanque, plantas e ciclo"]
  B -->|Biogás| D["Biodigestor em tambor: carga e tambores"]
  B -->|Sanidade| E["Levantamento de broca e ferrugem sobre a amostra"]
  C --> F["2. Reunir os dados da sua fazenda"]
  D --> F
  E --> F
  F --> G["3. Executar o script ou invocar o MCP"]
  G --> H["4. Ler o resultado com limites e advertências"]
  H --> I["5. Provar primeiro num lote pequeno"]
  I --> J["6. Ajustar e aplicar com critério técnico"]
```

### 3. Verificação e qualidade

Nenhum número muda sem fonte verificada e condição declarada; o que não tem fonte trabalha-se com parâmetros e exemplos sintéticos marcados, nunca com dados reais de cafeicultores.

```mermaid
flowchart TD
  A["📥 Número novo ou correção proposta"] --> B{"Tem fonte verificada com DOI, capítulo ou método?"}
  B -->|Não| X["⚠️ Marcar como parâmetro ou exemplo sintético"]
  B -->|Sim| C["📝 Atualizar só a lógica canônica"]
  X --> C
  C --> D["🧪 Executar os testes com unittest"]
  D --> E{"Passam os testes e o exemplo sintético?"}
  E -->|Não| Y["↩️ Corrigir na fonte do cálculo"]
  Y --> D
  E -->|Sim| F["👀 Revisar advertências, limites e rótulo do produto"]
  F --> G["✅ Publicar com a fonte citada"]
```

---

*Fechamento (revisão 2026-12-13): ativo e em manutenção pela casa. Uso: seguir Uso; cada calculadora valida-se com o dado de campo antes de aplicar uma dose. Sem chaves, tokens nem dados privados neste README; os segredos vivem fora do repositório, no cofre seguro. Autor: Lucas Mateo Tabares Franco.*

<!-- donaciones-lucas-mateo -->
## Apoie este projeto

Este projeto é gratuito e de código aberto sob a sua licença, e assim continuará. Se você o achar útil e quiser apoiar o trabalho de Lucas Mateo Tabares Franco, pode fazer uma doação voluntária. Doar não é requisito para usá-lo, não compra funções nem suporte e não muda a licença.

- **ID do Binance Pay (UID da Binance):** `73300140`

<details>
<summary>Doação em criptomoedas</summary>

- **USDT (rede BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (rede Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (rede Tron / TRC20; depósito mínimo >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Use apenas a rede indicada para cada ativo; enviar por outra rede pode causar a perda dos fundos.
</details>
