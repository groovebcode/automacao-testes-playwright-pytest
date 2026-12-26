# Diário de Bordo — Automação de Testes (Playwright + pytest)

## 21/12/2026 (Segunda) — 2 horas

**Horas trabalhadas:** 2 horas

**O que foi feito:**

* Criação do repositório no GitHub: [automacao-testes-playwright-pytest](https://github.com/groovebcode/automacao-testes-playwright-pytest)
* README.md com o padrão obrigatório do roadmap
* Diário de Bordo criado
* Clone local realizado
* Ambiente virtual (.venv) criado e ativado
* Estrutura de pastas criada: `pages/`, `tests/`, `utils/`
* `requirements.txt` adicionado (playwright, pytest, pytest-playwright, pytest-html)
* `pytest.ini` configurado
* `BasePage` inicial criada (Page Object Model)
* `conftest.py` com fixture básica
* `.venv` recriado na raiz correta do repositório (`D:\CODES\automacao-testes-playwright-pytest`)
* Armazenamento dos navegadores do Playwright redirecionado para `D:\CODES\tools\ms-playwright` via variável de ambiente `PLAYWRIGHT_BROWSERS_PATH` (escopo `User`)
* Instalação do Chromium concluída via `playwright install chromium`
* Primeiro teste automatizado em `tests/test_home.py` executado com sucesso (`pytest` passando e gerando `report.html`)

**Problemas encontrados e soluções:**

* **Problema 1 (ExecutionPolicy no PowerShell):** O PowerShell bloqueou a execução do `Activate.ps1` por política de execução.
  * **Como resolveu:** Escolheu a opção **[R] Executar uma vez** no prompt de segurança do PowerShell.

* **Problema 2 (Ambiente virtual fora do diretório do projeto):** O `.venv` foi criado inicialmente em `D:\CODES` em vez da raiz do repositório (`D:\CODES\automacao-testes-playwright-pytest`).
  * **Como resolveu:** Desativou e removeu o `.venv` de `D:\CODES`, recriando e ativando o ambiente virtual dentro da pasta do projeto.

* **Problema 3 (Armazenamento dos navegadores do Playwright no disco `C:`):** Por padrão, o `playwright install` salva os binários em `%USERPROFILE%\AppData\Local\ms-playwright`, ocupando espaço no disco `C:`.
  * **Como resolveu:** Configurou `PLAYWRIGHT_BROWSERS_PATH` apontando para `D:\CODES\tools\ms-playwright` (na sessão atual e de forma permanente no escopo `User`) e instalou apenas o `chromium`.

* **Problema 4 (`SyntaxError` por regex no estilo JS em `tests/test_home.py`):** O `pytest` falhou na coleta ao usar `/Playwright/` dentro de `expect(page).to_have_title(...)`.
  * **Como resolveu:** Adicionou `import re` em `tests/test_home.py` e substituiu o literal `/Playwright/` por `re.compile(r"Playwright")`.

* **Problema 5 (Falha de asserção no *heading* principal do `playwright.dev`):** O teste abriu a página e validou o título, mas falhou com `AssertionError` (`<element(s) not found>`) porque o locator buscava o texto antigo `"Playwright enables reliable end-to-end testing"`.
  * **Como resolveu:** Conferiu o texto atual da página `playwright.dev` e atualizou o locator do *heading* para `"Playwright enables reliable web automation for testing, scripting, and AI agents."`.

**Aprendizados / Observações:**

* No Windows, scripts de ativação do venv podem ser bloqueados pela ExecutionPolicy. A opção "Executar uma vez" resolve sem alterar a política do sistema.
* No `SetEnvironmentVariable(..., "User")`, o terceiro parâmetro representa o escopo da variável no Windows, e não o nome da conta do usuário.
* Em Python/Playwright, expressões regulares em asserções como `to_have_title` precisam ser compiladas com `re.compile(...)` (não existe literal `/.../` como no JavaScript).
* Asserções com texto exato ficam sensíveis a mudanças de copy no site alvo; usar regex parcial ou checar por `level=1` aumenta a resiliência.
* Próximo passo: avançar para o POM simples concreto (`HomePage`) e novos casos de teste no dia 22/12.

---

## 22/12/2026 (Terça) — 4 horas

**Horas trabalhadas:** 4 horas

**O que foi feito:**

* Criação do Page Object concreto `pages/home_page.py` com a classe `HomePage(BasePage)`, centralizando localizadores (`main_heading`, `docs_link`, `get_started_link`) e métodos (`open`, `get_main_heading_text`, `is_main_heading_visible`, `click_docs`).
* Refatoração de `tests/test_home.py` para consumir `HomePage` em vez de acessar `page` diretamente, mantendo a validação de título com `re.compile`.
* Ampliação/ajuste da suíte para 4 testes básicos passando:
  * `test_abrir_site_e_verificar_titulo`
  * `test_heading_principal_visivel`
  * `test_heading_principal_tem_texto_esperado`
  * `test_link_docs_visivel_e_navegacao`
* Revisão do `conftest.py`: mantida a sobrescrita de `browser_context_args` (viewport `1280x720` e locale `pt-BR`) aproveitando as fixtures nativas do `pytest-playwright`.
* Confirmação dos `__init__.py` em `pages/` e `tests/` e criação de `utils/__init__.py`.
* Configuração do `.gitignore` para excluir `.venv/`, caches (`__pycache__/`, `.pytest_cache/`) e relatórios gerados (`report.html`, `last_report.html`).
* Execução completa de `pytest -v`: **4 passed in 3.27s** no Chromium, com geração automática de `report.html`.
* Commit realizado: `feat: add simple POM structure with HomePage and 4 passing basic tests`.

**Problemas encontrados e soluções:**

* **Problema 1 (Dúvida sobre possível conflito no `conftest.py` com o `pytest-playwright`):** Havia receio de que a fixture `browser_context_args` estivesse sobrescrevendo ou conflitando com as fixtures internas do plugin.
  * **Como resolveu:** Confirmado que a função apenas faz merge (`**browser_context_args`) com os argumentos padrão do contexto; as fixtures `browser`, `context` e `page` continuam sendo fornecidas pelo plugin, sem necessidade de fixtures manuais.

* **Problema 2 (Relatórios HTML aparecendo na raiz do projeto — `report.html` e `last_report.html`):** Os arquivos gerados a cada execução poderiam poluir o versionamento no Git.
  * **Como resolveu:** Adicionou ambos os arquivos (e eventuais pastas de relatório/cache) ao `.gitignore`, entendendo que são artefatos de execução e não código-fonte.

**Aprendizados / Observações:**

* Page Object Model (POM): localizadores e ações da página devem ficar encapsulados na classe Page; asserções (`expect`/`assert`) permanecem somente nos arquivos de teste.
* `HomePage(BasePage)` reaproveita métodos genéricos (`navigate`, `get_title`, `wait_for_load`) e concentra os elementos específicos da página inicial.
* Com `pytest-playwright`, não se deve declarar fixtures manuais de `browser` ou `page`; apenas customizar `browser_context_args` / `browser_type_launch_args` quando necessário.
* Relatórios HTML do `pytest-html` são evidências voláteis de execução; devem ser ignorados pelo Git.
* Próximo passo (23/12): criar testes de formulário e busca, refinar seletores (roles, labels, `data-testid`) e expandir os Page Objects conforme necessidade.

---

## 23/12/2026 (Quarta) — 4 horas

**Horas trabalhadas:** 4 horas

**O que foi feito:**

* Criação do Page Object `pages/search_page.py` (`SearchPage(BasePage)`) para a busca do `playwright.dev`, usando seletores baseados em `role` (`get_by_role`) e `re` para resultados e estado vazio.
* Criação da suíte `tests/test_search.py` cobrindo busca com termo válido (`test_busca_com_termo_valido`) e busca sem resultados (`test_busca_sem_resultados`).
* Criação do Page Object `pages/form_page.py` (`FormPage(BasePage)`) com formulário HTML local de demonstração e seletores semânticos (`get_by_label`, `get_by_role`, `get_by_test_id`).
* Criação da suíte `tests/test_form.py` cobrindo envio válido (`test_envio_formulario_valido`) e validação de campos obrigatórios vazios (`test_envio_formulario_campos_vazios`).
* Execução completa de `pytest` no `.venv`: **8 passed in 5.40s** no Chromium, com geração de `report.html`.
* Commit das alterações de código/testes separado do Diário de Bordo (`test(search-form): add search and form suites and fix empty results locator` / alterações em `search_page.py`).

**Problemas encontrados e soluções:**

* **Problema 1 (`test_search.py` criado inicialmente dentro de `pages/` e bloqueado para remoção):** O arquivo acabou duplicado em `pages/` e `tests/`, e o Windows impediu a exclusão/movimentação normal.
  * **Como resolveu:** Confirmou a cópia válida em `tests/test_search.py` e removeu `pages/test_search.py` via PowerShell com `Remove-Item -Force`.

* **Problema 2 (*Strict mode violation* em `test_busca_sem_resultados`):** O locator `page.locator(".DocSearch-NoResults, .DocSearch-Title").filter(...)` casou com 2 elementos simultâneos no modal do DocSearch (container e título interno), falhando no `expect(...).to_be_visible()`.
  * **Como resolveu:** Ajustou o locator em `pages/search_page.py` para o seletor aninhado `.DocSearch-NoResults .DocSearch-Title` com `.filter(...)` e `.first` (após importar `re` corretamente).

**Aprendizados / Observações:**

* No Playwright, `expect().to_be_visible()` exige unicidade em *strict mode*; seletores com vírgula ou muito amplos aumentam o risco de colisão em modais de terceiros.
* Usar um formulário HTML local em `FormPage` evita *flakiness* de rede externa e mantém o escopo de testes de formulário determinístico.
* Separar o commit das alterações de scripts do commit do `Diario_de_Bordo.md` mantém o histórico mais limpo.
* Próximo passo (24/12): configurar/refinar relatório HTML (`pytest-html`), adicionar markers (`smoke`, `regression`), melhorar mensagens de asserção e refatorar/revisar o código.

---

## 24/12/2026 (Quinta) — 3 horas

**Horas trabalhadas:** 3 horas

**O que foi feito:**

* Registro dos markers `smoke` e `regression` no `pytest.ini`.
* Aplicação dos decorators `@pytest.mark.smoke` e `@pytest.mark.regression` em `tests/test_home.py`, `tests/test_search.py` e `tests/test_form.py`.
* Validação da execução filtrada com `pytest -m smoke` e `pytest -m regression`.
* Melhoria nas mensagens de asserção em `tests/test_home.py` para facilitar o diagnóstico em eventuais falhas.
* Conferência do relatório HTML gerado pelo `pytest-html` (`report.html`) e confirmação de que `report.html` e `last_report.html` permanecem ignorados no `.gitignore`.
* Revisão dos Page Objects (`base_page.py`, `home_page.py`, `search_page.py` e `form_page.py`): confirmado que não há `try/except` engolindo exceções silenciosamente.
* Execução completa da suíte dentro do `.venv` com **8/8 testes passando** e `report.html` atualizado.
* Commit das alterações de markers/testes realizado separado do Diário de Bordo (`feat(tests): add smoke and regression markers`).

**Problemas encontrados e soluções:**

* **Problema 1 (`NameError: name 'pytest' is not defined` na coleta de `test_form.py` e `test_home.py`):** Os decorators `@pytest.mark.*` foram adicionados sem `import pytest` no topo desses arquivos.
  * **Como resolveu:** Adicionou `import pytest` no topo de `tests/test_form.py` e `tests/test_home.py` e validou novamente com `pytest -m smoke` e `pytest -m regression`.

* **Problema 2 (`fixture 'page' not found` — 8 errors ao rodar `pytest`):** O comando foi executado fora do ambiente virtual (`.venv`), caindo no Python global onde o plugin `pytest-playwright` não está instalado.
  * **Como resolveu:** Ativou o ambiente virtual (`.\.venv\Scripts\Activate.ps1`) e reexecutou `pytest`, carregando o plugin corretamente e passando 8/8.

**Aprendizados / Observações:**

* Markers funcionam como etiquetas de metadados/filtros para classificar cenários (`smoke` para caminho crítico e verificação rápida; `regression` para fluxos completos e bordas). Eles são registrados no `pytest.ini` e aplicados em `tests/*.py`, nunca nos Page Objects (`pages/*.py`).
* Sempre conferir o prefixo `(.venv)` no terminal antes de rodar `pytest` para evitar cair no Python global.
* O `report.html` reflete sempre a **última execução** (filtrada ou completa), por isso é importante rodar `pytest` inteiro ao fechar o dia.
* Próximo passo (25/12): descanso de Natal (opcional: revisão leve); em 26/12 entram polimento final e `README.md` completo.

---

## 25/12/2026 (Sexta) — Descanso (Natal)

**Horas trabalhadas:** 0 horas

* Dia reservado para descanso conforme o roadmap.

---

## 26/12/2026 (Sábado) — 4 horas

**Horas trabalhadas:** 4 horas *(ajuste se necessário)*

**O que foi feito:**

* Revisão e consolidação completa do `README.md`, reunindo datas do projeto, objetivo, stack, estrutura de pastas, instruções de setup (incluindo dicas para Windows / `PLAYWRIGHT_BROWSERS_PATH`), comandos de execução com filtros (`pytest`, `pytest -m smoke`, `pytest -m regression`), funcionamento dos relatórios e aprendizados principais.
* Execução completa da suíte dentro do `.venv` (`pytest`): **8 passed in 20.92s** no Chromium (`test_form.py`, `test_home.py` e `test_search.py`).
* Geração e validação do relatório HTML (`report.html` via `pytest-html v4.1.1`), gerado em **26-Dec-2026 às 12:53:25**, confirmando **8 Passed, 0 Failed, 0 Skipped, 0 Errors**.
* Captura de evidências visuais (prints do terminal e do `report.html`) para composição do portfólio.
* Revisão completa do `Diario_de_Bordo.md` (registros de 21/12 a 26/12).

**Problemas encontrados e soluções:**

* Nenhum bloqueio técnico relevante na execução final da suíte — todos os 8 testes passaram de primeira dentro do `.venv`.

**Aprendizados / Observações:**

* Manter evidências visuais (prints do terminal e do `report.html`) em uma pasta dedicada no repositório (ex.: `docs/`) e referenciá-las no `README.md` agrega clareza imediata para quem avalia o portfólio.
* O tempo total acumulado até hoje soma **17 horas** (2h + 4h + 4h + 3h + 4h), pronto para a revisão final do Projeto 1 prevista para o dia 27/12/2026.