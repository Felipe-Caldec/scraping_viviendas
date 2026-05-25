from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import csv
from datetime import datetime
from time import sleep
import time

# falta separar baño, dorm, superf.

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
market = 'Casa Juana'
url= 'https://lacasadejuana.cl/propiedades-venta/'
driver.get(url)
sleep(6)
#Scroll
duracion = 30
end_time = time.time() + duracion

while time.time() < end_time:

    driver.execute_script("window.scrollBy(0, 600);")

    time.sleep(2)

viviendas_csv=[]

cards= driver.find_elements(By.XPATH, "//div[contains(@class, 'card-body')]")

for card in cards:

    try:
        precio= card.find_element(By.XPATH, ".//span[contains(@class, 'price-display')]").text
    except:
        precio = None

    try:
        descripcion= card.find_element(By.XPATH, ".//h3[contains(@class, 'cj-card__title')]").text
    except:
        descripcion = None

    try:
        ubicacion = card.find_element(By.XPATH, ".//p[contains(@class, 'cj-card__title')]").text
    except:
        ubicacion = None
    try:
        caracteristicas = card.find_element(By.XPATH, ".//div[contains(@class, 'cj-card__text__description')]").text
    except:
        caracteristicas = None

    viviendas_csv.append((precio, descripcion, ubicacion, caracteristicas, market, fecha))

driver.quit()

with open(f"viviendas_casajuana_{fecha}.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(['Precio','Descripcion','Ubicacion','Caracteristicas','Market','Fecha'])
    writer.writerows(viviendas_csv)