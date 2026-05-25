from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import csv
from datetime import datetime
from time import sleep

# falta separar baño, dorm, superf.

opts = Options()
opts.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; 64win; 64x)")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options= opts
)

fecha = datetime.now().strftime('%d-%m-%Y')
market = 'Icasas'


base = 'https://www.icasas.cl/venta/casas,departamentos/santiago/macul'
viviendas_csv=[]

for pagina in range(1,6):

    if pagina == 1:
        url= base
    else:
        url = f"{base}/p_{pagina}"

    driver.get(url)
    sleep(6)

    cards= driver.find_elements(By.XPATH, "//div[contains(@class, 'data')]")

    for card in cards:

        try:
            precio= card.find_element(By.XPATH, ".//div[contains(@class, 'price')]").text
        except:
            precio = None

        try:
            descripcion= card.find_element(By.XPATH, ".//h2[contains(@class, 'title')]").text
        except:
            descripcion = None

        try:
            ubicacion = card.find_element(By.XPATH, ".//div[contains(@class, 'adCharacteristics')]").text
        except:
            ubicacion = None
        try:
            caracteristicas = card.find_element(By.XPATH, ".//p[contains(@class, 'description')]").text
        except:
            caracteristicas = None

        viviendas_csv.append((precio, descripcion, ubicacion, caracteristicas, market, fecha))

driver.quit()

with open(f"viviendas_icasas_{fecha}.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(['Precio','Descripcion','Ubicacion','Caracteristicas','Market','Fecha'])
    writer.writerows(viviendas_csv)