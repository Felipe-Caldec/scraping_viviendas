from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import csv
from datetime import datetime
from time import sleep

opts = Options()
opts.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; 64win; 64x)""AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/136.0.0.0 Safari/537.36")
opts.add_argument("--disable-blink-features=AutomationControlled")
opts.add_argument("--lang=es-CL")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options= opts
)
fecha = datetime.now().strftime('%d-%m-%Y')
market = 'Yapo'
viviendas_csv = []

for pagina in range(1,10):
    url = f'https://www.yapo.cl/bienes-raices-venta-de-propiedades-casas/region-metropolitana-macul.{pagina}?q=withcat.bienes-raices-venta-de-propiedades-casas,bienes-raices-venta-de-propiedades-apartamentos'
    driver.get(url)
    sleep(7)

    cards= driver.find_elements(By.XPATH, "//div[contains(@class, 'grid__item')]")

    for card in cards:

        try:
            precio = card.find_element(By.XPATH, ".//div[contains(@class, 'tile__price')]").text
        except:
            precio= None

        try:
            ubicacion = card.find_element(By.XPATH, ".//div[contains(@class, 'tile__location')]").text
        except:
            ubicacion = None

        try:
            descripcion = card.find_element(By.XPATH, ".//ul[contains(@class, 'tile__details')]//li[1]").text
        except:
            descripcion = None

        # PROBAR
        try:
            titulo = card.find_element(By.XPATH, ".//span[contains(@class, 'tile__title')]").text
        except:
            titulo = None

        viviendas_csv.append((precio, ubicacion, descripcion,titulo, market, fecha))
driver.quit()


with open(f"viviendas_yapo_{fecha}.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(['Precio','Ubicacion','Descripcion','Titulo','Market', 'Fecha'])
    writer.writerows(viviendas_csv)