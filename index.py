from playwright.sync_api import sync_playwright
from dotenv import load_dotenv
import os

load_dotenv()
usuario = os.getenv("USER")
contraseña = os.getenv("PASSWORD")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://pedco.uncoma.edu.ar/login")
    page.fill('input[name="username"]', usuario)
    page.fill('input[name="password"]', contraseña)
    page.click('button[type="submit"]')
    page.wait_for_load_state("networkidle")
    page.goto("https://pedco.uncoma.edu.ar/course/view.php?id=1891&section=2")

    links = page.locator("a").evaluate_all(""" elements => elements.map(e => e.href) """)
    links_resources = [
        link for link in links
        if "resource" in link
    ]

    for link in links_resources:
        page.goto(link) # retorna código fuente de la página
        response = context.request.get(page.url) # retorna solicitud HTTP
        file = page.url.split("/")[-1]
        with open("pdfs/" + file, "wb") as f:
            f.write(response.body())
        print("pdf descargado: " + page.url)
        
    browser.close()