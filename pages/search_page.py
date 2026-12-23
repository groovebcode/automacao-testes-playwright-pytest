from playwright.sync_api import Page
from pages.base_page import BasePage


class SearchPage(BasePage):
    """Page Object para a busca do site Playwright."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.search_button = page.get_by_role("button", name="Search")
        self.search_input = page.get_by_role("searchbox", name="Search")
        self.results = page.locator(".DocSearch-Hit")
        self.no_results_message = page.get_by_text("No results for")

    def open_search(self):
        self.search_button.click()
        self.search_input.wait_for(state="visible")

    def search(self, term: str):
        self.open_search()
        self.search_input.fill(term)