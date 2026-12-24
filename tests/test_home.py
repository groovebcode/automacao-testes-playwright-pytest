from playwright.sync_api import Page, expect
from pages.home_page import HomePage
import re
import pytest

@pytest.mark.smoke
def test_abrir_site_e_verificar_titulo(page: Page):
    """Teste 1: abre o site e verifica o título usando HomePage."""
    home = HomePage(page)
    home.open()

    expect(page).to_have_title(re.compile(r"Playwright"))


@pytest.mark.smoke
def test_heading_principal_visivel(page: Page):
    """Teste 2: o heading principal está visível."""
    home = HomePage(page)
    home.open()

    expect(home.main_heading).to_be_visible()


@pytest.mark.smoke
def test_heading_principal_tem_texto_esperado(page: Page):
    """Teste 3: valida o texto do heading principal."""
    home = HomePage(page)
    home.open()

    texto = home.get_main_heading_text()
    assert "Playwright" in texto
    assert len(texto.strip()) > 0


@pytest.mark.smoke
def test_link_docs_visivel_e_navegacao(page: Page):
    """Teste 4: link Docs visível e leva para a documentação."""
    home = HomePage(page)
    home.open()

    expect(home.docs_link).to_be_visible()
    home.click_docs()

    expect(page).to_have_url(re.compile(r"/docs/"))