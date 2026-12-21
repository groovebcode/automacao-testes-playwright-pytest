# Automação de Testes Web com Playwright + pytest

**Data de início:** 21/12/2026  
**Data de conclusão:** —  
**Tempo total investido:** —  

## Objetivo

Criar uma suíte de testes automatizados de um site público, organizada com **Page Object Model**, relatórios e boa documentação.

## Tecnologias usadas

- Python 3.x
- Playwright
- pytest
- pytest-html (relatórios)

## Como rodar o projeto

```bash
# 1. Clonar o repositório
git clone https://github.com/groovebcode/automacao-testes-playwright-pytest.git
cd automacao-testes-playwright-pytest

# 2. Criar e ativar ambiente virtual
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/Mac
source .venv/bin/activate

# 3. Instalar dependências
pip install -r requirements.txt
playwright install

# 4. Executar os testes
pytest --html=report.html
```

## Estrutura do Projeto

```
.
├── pages/              # Page Objects
├── tests/              # Casos de teste
├── utils/              # Utilitários
├── requirements.txt
├── pytest.ini
├── README.md
└── Diario_de_Bordo.md
```

## Principais aprendizados

*(Será preenchido ao final do projeto)*

---

Projeto 1 do [Roadmap de Projetos - Retorno ao Mercado (QA / Automação / IA)](../)
