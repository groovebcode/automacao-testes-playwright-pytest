from playwright.sync_api import Page, expect
from pages.base_page import BasePage
import re


def test_abrir_site_e_verificar_titulo(page: Page):
    """Primeiro teste: abre o site e verifica o título."""
    base = BasePage(page)
    base.navigate("https://playwright.dev/")

    # Verifica que o título contém "Playwright"
    #expect(page).to_have_title(/Playwright/)
    expect(page).to_have_title(re.compile(r"Playwright"))

    # Verificação extra: o heading principal está visível - forma especifica, por texto
    #expect(page.get_by_role("heading", name="Playwright enables reliable web automation for testing, scripting, and AI agents.")).to_be_visible()
    
    #Verificação extra: o heading principal está visível - forma genérica, por heading
    heading = page.get_by_role("heading", level=1)
    expect(heading).to_be_visible()
