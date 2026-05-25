from playwright.sync_api import sync_playwright
import csv
from datetime import datetime


playwright = sync_playwright().start()
browser = playwright.chromium.launch(headless=False)
context = browser.new_context()
page = context.new_page()

#https://listado.mercadolibre.cl/inmuebles/venta/rm-metropolitana/macul/macul_Desde_49_NoIndex_True
products = []

tienda = "Mercado Libre"
fecha = datetime.now().strftime("%d-%m-%Y")

for pagina in range(1,2):

    base = f"https://listado.mercadolibre.cl/inmuebles/venta/rm-metropolitana/macul"
    desde = pagina * 48 + 1
    if pagina == 0:
        url = f"{base}/macul_NoIndex_True"
    else:
        url = f"{base}/macul_Desde_{desde}_NoIndex_True"
    page.goto(url)

    page.wait_for_selector("div.poly-card__content",state="attached",timeout=30000)
    items = page.query_selector_all("div.poly-card__content")

    for item in items:
        ubicacion = item.query_selector("span.poly-component__location")
        precio = item.query_selector("div.poly-price__current")
        caracteristicas = item.query_selector("div.poly-component__attributes-list")
        proyecto = item.query_selector("h3")

        #link = item.query_selector("a").get_attribute("href")

        ubicacion_val = ubicacion.inner_text()
        precio_val = precio.inner_text().replace(".","")
        caracteristicas_val = caracteristicas.inner_text()
        proyecto_val = proyecto.inner_text()
        products.append((ubicacion_val,precio_val,caracteristicas_val,proyecto_val,tienda,fecha))

print(len(products))

browser.close()
playwright.stop()

with open(f"viviendas_ml_{fecha}.csv", "w", newline="", encoding="utf-8") as f:
    writer= csv.writer(f)
    writer.writerow(['Ubicacion', 'Precio', 'Caracteristicas','Proyecto', 'Tienda', 'Fecha'])
    writer.writerows(products)