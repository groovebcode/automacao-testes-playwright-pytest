# Automação de Testes Web com Playwright + pytest

**Data de início:** 21/12/2026

**Data de conclusão:** 26/12/2026

**Tempo total investido:** 17 horas *(2h em 21/12 + 4h em 22/12 + 4h em 23/12 + 3h em 24/12 + 4h em 26/12 — confira com o `Diario_de_Bordo.md`)*

## Objetivo

Criar uma suíte de testes automatizados web de um site público (`playwright.dev`, além de um formulário HTML local determinístico), organizada com **Page Object Model (POM)**, execução filtrada por *markers*, relatórios HTML e documentação completa para portfólio.

## Tecnologias usadas

* **Python 3.x** (ambiente virtual `.venv`)

* **Playwright** (`pytest-playwright`)

* **pytest** (runner e organização por *markers*)

* **pytest-html** (relatórios autocontidos em HTML)

## Estrutura do Projeto

```
.
├── docs/                   # Evidências visuais de execução (prints/GIFs)
├── pages/                  # Page Objects (BasePage, HomePage, SearchPage, FormPage)
├── tests/                  # Casos de teste (test_home.py, test_search.py, test_form.py)
├── utils/                  # Utilitários de apoio
├── conftest.py             # Customizações de contexto (viewport, locale)
├── pytest.ini              # Configurações de addopts, testpaths e markers
├── requirements.txt        # Dependências do projeto
├── .gitignore              # Ignora .venv, caches e relatórios HTML gerados
├── README.md
└── Diario_de_Bordo.md      # Registro diário de progresso, bugs e aprendizados

```

## Como rodar o projeto

```
# 1. Clonar o repositório
git clone https://github.com/groovebcode/automacao-testes-playwright-pytest.git
cd automacao-testes-playwright-pytest

# 2. Criar e ativar o ambiente virtual
python -m venv .venv
# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1
# Windows (CMD)
.venv\Scripts\activate
# Linux / macOS
source .venv/bin/activate

# 3. Instalar dependências e o navegador Chromium
pip install -r requirements.txt
playwright install chromium

```

> **Dica (Windows):** Se o PowerShell bloquear a execução do `Activate.ps1`, você pode escolher a opção de executar uma vez no prompt ou rodar os comandos diretamente via `.\.venv\Scripts\python.exe -m pytest`.
>
> **Otimização de disco:** É possível redirecionar o cache de navegadores do Playwright definindo a variável de ambiente `PLAYWRIGHT_BROWSERS_PATH` (ex.: `D:\CODES\tools\ms-playwright`).

### Executando os testes

```
# Suíte completa (gera report.html automaticamente via pytest.ini)
pytest

# Apenas testes críticos / verificação rápida (smoke)
pytest -m smoke

# Apenas testes de regressão e cenários de borda
pytest -m regression

# Gerando relatório explicitamente
pytest --html=report.html

```

## Relatórios e Evidências de Execução

A configuração do `pytest.ini` inclui `--html=report.html --self-contained-html`, gerando automaticamente um relatório HTML completo a cada execução. Os arquivos gerados (`report.html`, `last_report.html`) ficam fora do versionamento via `.gitignore` por serem artefatos voláteis de execução.

### Prints da execução (26/12/2026)

Salvei os prints na pasta `docs/` com os nomes abaixo para que sejam exibidos automaticamente no GitHub:

 output_print.png

report_html_print.png

## Principais aprendizados

* **Page Object Model (POM):** separar localizadores e ações (`pages/`) das asserções e cenários (`tests/`) melhora a legibilidade e facilita a manutenção quando o site alvo muda.

* **Seletores resilientes e *strict mode*:** priorizar `get_by_role`, `get_by_label` e `get_by_test_id` reduz fragilidade. Em *strict mode*, o Playwright exige que o locator aponte para um único elemento — reforçado ao ajustar o modal de busca (`DocSearch`).

* **Auto-retry com `Locator` + `expect()`:** diferentemente de asserções estáticas sobre strings, o `expect()` do Playwright aguarda automaticamente a condição ficar verdadeira até o timeout, reduzindo *flakiness*.

* **Isolamento de ambiente e `pytest-playwright`:** rodar sempre dentro do `.venv` garante que plugins e fixtures (`page`, `browser_context_args`) sejam carregados corretamente, evitando erros como `fixture 'page' not found`.

* **Organização por *markers* e testes determinísticos:** classificar cenários com `@pytest.mark.smoke` e `@pytest.mark.regression` agiliza a execução em pipelines/CI, enquanto o uso de um formulário HTML local em `FormPage` evita instabilidades de rede externa.

* **Documentação e rastreabilidade:** manter o `Diario_de_Bordo.md` atualizado e separar commits de código e documentação torna a evolução do projeto clara para revisões técnicas.

Projeto 1 do [Roadmap de Projetos - Retorno ao Mercado (QA / Automação / IA)](../)