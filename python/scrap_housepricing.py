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
opts.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; 64win; 64x)""AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/136.0.0.0 Safari/537.36")
opts.add_argument("--disable-blink-features=AutomationControlled")
opts.add_argument("--lang=es-CL")


driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options= opts
)

fecha = datetime.now().strftime('%d-%m-%Y')
market = 'House Pricing'
viviendas_csv=[]
for pagina in range(1,8):

    url= f'https://www.housepricing.cl/venta/casa-macul-metropolitana/?tipo_propiedad=departamento&operacion=Venta&region=Metropolitana&comuna=Macul&dormitorios=0&banios=0&m2_util=0&m2_total=0&barrio=Macul--&nombre_portal=&codigo_url=&sort_results=Recomendados&page={pagina}&precio_1=50000000&precio_2=100000000&precio_3=150000000&precio_4=200000000&precio_1_checked=0&precio_2_checked=0&precio_3_checked=0&precio_4_checked=0&precio_5_checked=0&filtro_bodega=0&filtro_estac=0&filtro_terraza=0&filtro_gimnasio=0&filtro_piscina=0'
    driver.get(url)
    sleep(6)

    cards= driver.find_elements(By.XPATH, "//div[contains(@class, 'py-4')]")

    for card in cards:

        try:
            precio= card.find_element(By.XPATH, ".//div/div[2]/div/a/div/span").text
        except:
            precio = None

        try:
            descripcion= card.find_element(By.XPATH, ".//ul").text
        except:
            descripcion = None

        viviendas_csv.append((precio, descripcion, market, fecha))

driver.quit()

with open(f"casas_housepricing_{fecha}.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(['Precio','Descripcion','Market', 'Fecha'])
    writer.writerows(viviendas_csv)