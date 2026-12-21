from playwright.sync_api import Page, expect
from pages.base_page import BasePage


def test_abrir_site_e_verificar_titulo(page: Page):
    """Primeiro teste: abre o site e verifica o título."""
    base = BasePage(page)
    base.navigate("https://playwright.dev/")

    # Verifica que o título contém "Playwright"
    expect(page).to_have_title(/Playwright/)

    # Verificação extra: o heading principal está visível
    expect(page.get_by_role("heading", name="Playwright enables reliable end-to-end testing")).to_be_visible()
