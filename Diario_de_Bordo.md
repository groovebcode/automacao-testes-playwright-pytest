# Diário de Bordo — Automação de Testes (Playwright + pytest)

## 21/12/2026 (Segunda) — 2 horas

**Horas trabalhadas:** em andamento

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
* Próximo passo: versionar as correções seguindo Conventional Commits (ex.: `test(home): corrige sintaxe de regex e atualiza texto do heading esperado`) e avançar para novos casos de teste.