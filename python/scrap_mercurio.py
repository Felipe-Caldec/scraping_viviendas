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

fecha = datetime.now().strftime("%d-%m-%Y")
market = "El Mercurio"
viviendas_csv=[]


for pagina in range(0,10):

    url= f"https://www.propiedades.emol.com/propiedades/buscar?o=Venta&tp=Departamento-Casa&c=Macul&m=uf&p={pagina}"
    driver.get(url)

    cards = driver.find_elements(By.XPATH, "//div[contains(@class,'result')]")

    for card in cards:

        try:
            precio = card.find_element(By.XPATH, ".//div[@class='price']").text
        except:
            precio=None

        try:
            descripcion= card.find_element(By.XPATH, ".//div[contains(@class, 'description')]//a").text
        except:
            descripcion=None

        try:
            detalle= card.find_element(By.XPATH, ".//div[contains(@class, 'info')]//a").text
        except:
            detalle=None

        viviendas_csv.append((precio, descripcion, detalle, market, fecha))

driver.quit()

with open(f"viviendas_elmercurio_{fecha}.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(['Precio', 'Descripcion', 'Detalle', 'Market', 'Fecha'])
    writer.writerows(viviendas_csv)