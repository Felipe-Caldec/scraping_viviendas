from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from time import sleep
from datetime import datetime
import csv

# DEVUELVE MUCHAS CARD VACIAS, TIENE CORTA FUEGOS DE BOTS

opts = Options()
opts.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64)")

driver = webdriver.Chrome(
    service= Service(ChromeDriverManager().install()),
    options= opts
)

viviendas_csv = []
url = 'https://listado.mercadolibre.cl/venta-casas-en-venta-santiago-%2430.000.000'
driver.get(url)
sleep(7)

cards = driver.find_elements(By.XPATH, "//div[contains(@class, 'poly-card')]")

for card in cards:

    try:
        info = card.find_element(By.XPATH, ".//span[contains(@class,'poly-component__headline')]").text.strip()
    except:
        info = None
    try:
        ubicacion = card.find_element(By.XPATH, ".//span[contains(@class,'poly-component__location')]").text.strip()
    except:
        ubicacion = None
    try:
        precio = card.find_element(By.XPATH,".//span[contains(@class,'andes-money-amount')]").text.strip()
    except:
        precio = None
    try:
        baños = card.find_element(By.XPATH, ".//ul[contains(@class,'poly-attributes_list')]//li[2]").text.strip()
    except:
        baños = None
    try:
        dormitorio = card.find_element(By.XPATH, ".//ul[contains(@class,'poly-attributes_list')]//li[1]").text.strip()
    except:
        dormitorio = None
    try:
        m2 = card.find_element(By.XPATH, ".//ul[contains(@class,'poly-attributes_list')]//li[3]").text.strip()
    except:
        m2 = None

    viviendas_csv.append((info,ubicacion,precio,baños,dormitorio,m2))

driver.quit()

print(viviendas_csv)

with open("viviendas_portal.csv", "w", newline="", encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['Tipo','Ubicacion', 'Precio','Dormitorio','Baño','Superficie'])
    writer.writerows(viviendas_csv)
    
print(len(viviendas_csv))

