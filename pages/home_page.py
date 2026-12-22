from playwright.sync_api import Page
from pages.base_page import BasePage


class HomePage(BasePage):
    """Page Object da página inicial do Playwright."""

    URL = "https://playwright.dev/"

    def __init__(self, page: Page):
        super().__init__(page)

        # Localizadores ficam centralizados aqui
        self.main_heading = page.get_by_role("heading", level=1)
        self.docs_link = page.get_by_role("link", name="Docs")
        self.get_started_link = page.get_by_role("link", name="Get started")

    def open(self):
        """Abre a home do Playwright."""
        self.navigate(self.URL)

    def get_main_heading_text(self) -> str:
        return self.main_heading.inner_text()

    def is_main_heading_visible(self) -> bool:
        return self.main_heading.is_visible()

    def click_docs(self):
        self.docs_link.click()