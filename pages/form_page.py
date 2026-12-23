from playwright.sync_api import Page
from pages.base_page import BasePage


FORM_HTML = """
<!DOCTYPE html>
<html lang="pt-BR">
<body>
  <h1>Cadastro de Contato</h1>
  <form id="contact-form">
    <label for="name">Nome</label>
    <input id="name" type="text" required />

    <label for="email">E-mail</label>
    <input id="email" type="email" required />

    <button type="submit">Enviar</button>
  </form>
  <p data-testid="feedback-msg"></p>
  <script>
    const form = document.getElementById('contact-form');
    const feedback = document.querySelector('[data-testid="feedback-msg"]');
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const name = document.getElementById('name').value.trim();
      const email = document.getElementById('email').value.trim();
      if (!name || !email.includes('@')) {
        feedback.textContent = 'Preencha os campos corretamente.';
        return;
      }
      feedback.textContent = `Cadastro enviado para ${name}`;
    });
  </script>
</body>
</html>
"""


class FormPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.name_input = page.get_by_label("Nome")
        self.email_input = page.get_by_label("E-mail")
        self.submit_button = page.get_by_role("button", name="Enviar")
        self.feedback = page.get_by_test_id("feedback-msg")

    def open_demo_form(self):
        self.page.set_content(FORM_HTML)

    def submit_form(self, name: str, email: str):
        self.name_input.fill(name)
        self.email_input.fill(email)
        self.submit_button.click()