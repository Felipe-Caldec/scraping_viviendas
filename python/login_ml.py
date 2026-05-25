from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False, slow_mo=300)

    context = browser.new_context()

    page = context.new_page()

    page.goto("https://www.mercadolibre.cl")

    input("Inicia sesión manualmente y luego presiona ENTER...")

    context.storage_state(path="estado.json")

    browser.close()