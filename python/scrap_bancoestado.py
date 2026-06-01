from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import csv
from datetime import datetime
from time import sleep

# SE CARGA PRESIONANDO +MAS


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
market = 'Bancoestado/Enlaceinmobiliario'

viviendas_csv=[]

cantidad_baños = 1

for pagina in range(0,1):

    url= f"https://bancoestado.enlaceinmobiliario.cl/listado/region-metropolitana/macul/departamento-casa/SD0-SH0/UFD0-UFH0/dormitorios/subsidios/{cantidad_baños}-banos/entrega/disponibilidad/usados"
    driver.get(url)

    cards = driver.find_elements(By.XPATH, "//div[contains(@class,'element-description-container')]")

    for card in cards:

        try:
            precio = card.find_element(By.XPATH, ".//div[contains(@class,'precio_desde')]").text
        except:
            precio=None

        try:
            descripcion= card.find_element(By.XPATH, ".//div[contains(@class, 'clp-publication-summary')]").text
        except:
            descripcion=None

        try:
            detalle= card.find_element(By.XPATH, ".//div[contains(@class, 'modelo_superficie')]").text
        except:
            detalle=None
            
        try:
            direccion= card.find_element(By.XPATH, ".//div[contains(class,'publication-title-list')]").text
        except:
            direccion=None
        viviendas_csv.append((precio, descripcion, detalle, direccion, market, fecha))

driver.quit()

with open(f"viviendas_bancoestado_{fecha}.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(['Precio', 'Descripcion', 'Detalle', 'Direccion','Market', 'Fecha'])
    writer.writerows(viviendas_csv)