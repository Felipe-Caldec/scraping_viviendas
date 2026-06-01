from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from time import sleep
from datetime import datetime
import csv


opts = Options()
opts.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0")

driver = webdriver.Chrome(
    service= Service(ChromeDriverManager().install()),
    options= opts)

fecha = datetime.now().strftime('%d-%m-%Y')
market = 'Toc Toc'
viviendas_csv = []


for pagina in range(1,4):
    url = 'https://www.toctoc.com/venta/departamento/metropolitana/santiago'
    driver.get(url)
    sleep(7)

    cards = driver.find_elements(By.XPATH, "//div[contains(@class,'contenedorCard')]")

    for card in cards:

        try:
            info = card.find_element(By.XPATH, ".//div[contains(@class,'infoPrincipal')]//p[contains(@class, 'infoTipo')]").text.strip()
        except:
            info = None
        try:
            ubicacion = card.find_element(By.XPATH, ".//div[contains(@class,'infoPrincipal')]//h5[contains(@class, 'nombre')]").text.strip()
        except:
            ubicacion = None
        try:
            precio_uf = card.find_element(By.XPATH, ".//div[contains(@class,'cardPrices')]//p[contains(@class, 'txtPrecioA-ds')]").text.strip()
        except:
            precio_uf = None
        try:
            baños = card.find_element(By.XPATH, ".//ul[contains(@class,'programa')]//li[2]/p").text.strip()
        except:
            baños = None
        try:
            dormitorio = card.find_element(By.XPATH, ".//ul[contains(@class,'programa')]//li[1]/p").text.strip()
        except:
            dormitorio = None
        try:
            m2 = card.find_element(By.XPATH, ".//p[contains(@class,'superficie')]").text.strip()
        except:
            m2 = None

        viviendas_csv.append((info, ubicacion, precio_uf, dormitorio, baños, m2, market, fecha))

driver.quit()

with open(f"viviendas_toctoc_{fecha}.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(['Tipo', 'Ubicacion','Precio','Dormitorio','Baño','Superficie', 'Fecha'])
    writer.writerows(viviendas_csv)

print(len(viviendas_csv))

    