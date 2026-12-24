from playwright.sync_api import Page, expect
from pages.home_page import HomePage
from pages.search_page import SearchPage
import pytest


@pytest.mark.smoke
def test_busca_com_termo_valido(page: Page):
    home = HomePage(page)
    search = SearchPage(page)

    home.open()
    search.search("assertions")

    expect(search.results.first).to_be_visible()


@pytest.mark.regression
def test_busca_sem_resultados(page: Page):
    home = HomePage(page)
    search = SearchPage(page)

    home.open()
    search.search("xyztermoinexistente12345")

    expect(search.no_results_message).to_be_visible()