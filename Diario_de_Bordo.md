# Diário de Bordo — Automação de Testes (Playwright + pytest)

## 21/12/2026 (Segunda) — 2 horas

**Horas trabalhadas:** em andamento

**O que foi feito:**
- Criação do repositório no GitHub: [automacao-testes-playwright-pytest](https://github.com/groovebcode/automacao-testes-playwright-pytest)
- README.md com o padrão obrigatório do roadmap
- Diário de Bordo criado
- Clone local realizado
- Ambiente virtual (.venv) criado e ativado
- Estrutura de pastas criada: `pages/`, `tests/`, `utils/`
- `requirements.txt` adicionado (playwright, pytest, pytest-playwright, pytest-html)
- `pytest.ini` configurado
- `BasePage` inicial criada (Page Object Model)
- `conftest.py` com fixture básica

**Problemas encontrados:**
- PowerShell bloqueou a execução do Activate.ps1 por política de execução (ExecutionPolicy)

**Como resolveu:**
- Escolheu a opção **[R] Executar uma vez** no prompt de segurança do PowerShell

**Aprendizados / Observações:**
- No Windows, scripts de ativação do venv podem ser bloqueados pela ExecutionPolicy. A opção "Executar uma vez" resolve sem alterar a política do sistema.
- Próximo passo: instalar as dependências (`pip install -r requirements.txt` + `playwright install`) e escolher o site alvo dos testes.
