import sys
from playwright.sync_api import sync_playwright

def test_login_valido(page):
    page.goto("https://the-internet.herokuapp.com/login", wait_until='domcontentloaded')
    page.fill("#username", "tomsmith")
    page.fill("#password", "SuperSecretPassword!")
    page.click("button[type=submit]")
    page.wait_for_selector(".flash", timeout=5000)
    assert "You logged" in page.content()
    page.wait_for_timeout(5000)

def test_formulario(page):
    page.goto("https://demoqa.com/automation-practice-form", wait_until='domcontentloaded')
    page.fill("#firstName", "Carlos")
    page.fill("#lastName", "Lira")
    page.click("label[for='gender-radio-1']")
    page.evaluate('window.scrollBy(0, 600)')
    page.locator("#submit").click()
    page.wait_for_selector(".modal-content", timeout=5000)
    assert "Thanks" in page.content()
    page.wait_for_timeout(10000)

def test_upload_arquivo(page):
    page.goto("https://the-internet.herokuapp.com/upload", wait_until='domcontentloaded')
    page.set_input_files("#file-upload", "../tests/upload_teste.txt")
    page.click("#file-submit")
    page.wait_for_selector("h3", timeout=5000)
    assert "File Uploaded!" in page.content()
    page.wait_for_timeout(10000)

def test_carregamento_lento(page):
    page.goto("https://the-internet.herokuapp.com/dynamic_loading/1", wait_until='domcontentloaded')
    page.click("#start button")
    page.wait_for_selector("#finish", state='visible', timeout=15000)
    assert "Hello World" in page.content()

def test_maps_localizacao(page):
    page.goto("https://www.google.com/maps", wait_until='domcontentloaded')
    page.wait_for_selector("input#searchboxinput", state='visible', timeout=15000)
    page.fill("input#searchboxinput", "Escola Politécnica de Pernambuco")
    page.wait_for_selector("button[aria-label='Pesquisar']", state='visible', timeout=10000)
    page.click("button[aria-label='Pesquisar']")
    page.wait_for_timeout(10000)
    page.wait_for_selector("input#searchboxinput", state='visible', timeout=15000)
    assert "Recife" in page.content()
    page.wait_for_timeout(8000)

def test_github_search(page):
    page.goto("https://github.com/search?q=antlr+python", wait_until='domcontentloaded')
    page.wait_for_selector("div[data-testid='results-list']", state='visible', timeout=10000)
    assert "antlr" in page.content()
    page.wait_for_timeout(6000)

def run_tests(test_to_run=None):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        context.tracing.start(screenshots=True, snapshots=True, sources=True)
        page = context.new_page()
        try:

            if test_to_run in (None, 'login_valido'):
                test_login_valido(page)

            if test_to_run in (None, 'formulario'):
                test_formulario(page)

            if test_to_run in (None, 'upload_arquivo'):
                test_upload_arquivo(page)

            if test_to_run in (None, 'carregamento_lento'):
                test_carregamento_lento(page)

            if test_to_run in (None, 'maps_localizacao'):
                test_maps_localizacao(page)

            if test_to_run in (None, 'github_search'):
                test_github_search(page)

        finally:
            context.tracing.stop(path='trace.zip')
            browser.close()

if __name__ == '__main__':
    if len(sys.argv) == 1:
        print('Uso: python saida_playwright.py <nome_do_teste> | all')
        sys.exit()

    arg = sys.argv[1]
    run_tests(arg if arg != 'all' else None)