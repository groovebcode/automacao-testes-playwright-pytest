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