from playwright.sync_api import Page, expect
from pages.form_page import FormPage
import pytest

@pytest.mark.regression
def test_envio_formulario_valido(page: Page):
    form = FormPage(page)
    form.open_demo_form()

    form.submit_form("Ana Silva", "ana@exemplo.com")

    expect(form.feedback).to_have_text("Cadastro enviado para Ana Silva")


@pytest.mark.regression
def test_envio_formulario_campos_vazios(page: Page):
    form = FormPage(page)
    form.open_demo_form()

    form.submit_form("", "")

    expect(form.name_input).to_have_attribute("required", "")