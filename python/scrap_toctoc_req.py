import requests
import pandas as pd
from datetime import datetime

fecha = datetime.now().strftime("d%-m%-Y%")


headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept": "application/json",
    "Referer": "https://site.com/"
}



viviendas = []
nombre_comuna = "Macul"
codigo_comuna = 342
tipo_vivienda = 2 # depto = 2 / casa = 1
# url tomada con f12 fech/xhr
for pagina in range(1,6):
    url = f"https://www.toctoc.com/gw-lista-seo/propiedades?filtros=%5B%7B%22id%22%3A%22tipo-de-busqueda%22%2C%22name%22%3A%22Tipo%20de%20b%C3%BAsqueda%22%2C%22type%22%3A%22radio%22%2C%22values%22%3A%5B%7B%22id%22%3A1%2C%22label%22%3A%22Comprar%22%2C%22value%22%3A%5B1%2C2%5D%7D%5D%2C%22selected%22%3Afalse%2C%22switch%22%3Afalse%2C%22buttons%22%3A%5B%5D%2C%22mainFilter%22%3Atrue%7D%2C%7B%22id%22%3A%22tipo-de-propiedad%22%2C%22name%22%3A%22Tipo%20de%20propiedad%22%2C%22type%22%3A%22check%22%2C%22values%22%3A%5B%7B%22id%22%3A2%2C%22label%22%3A%22Departamento%22%2C%22value%22%3A%5B{tipo_vivienda}%5D%7D%5D%2C%22selected%22%3Afalse%2C%22switch%22%3Afalse%2C%22buttons%22%3A%5B%5D%2C%22mainFilter%22%3Atrue%7D%2C%7B%22id%22%3A%22region%22%2C%22name%22%3A%22Regi%C3%B3n%22%2C%22type%22%3A%22select%22%2C%22values%22%3A%5B%7B%22id%22%3A13%2C%22label%22%3A%22Metropolitana%22%2C%22value%22%3A%5B13%5D%7D%5D%2C%22selected%22%3Afalse%2C%22switch%22%3Afalse%2C%22buttons%22%3A%5B%5D%7D%2C%7B%22id%22%3A%22comuna%22%2C%22name%22%3A%22Comuna%22%2C%22type%22%3A%22select%22%2C%22values%22%3A%5B%7B%22id%22%3A{codigo_comuna}%2C%22label%22%3A%22MAcul%22%2C%22value%22%3A%5B{codigo_comuna}%5D%7D%5D%2C%22selected%22%3Afalse%2C%22switch%22%3Afalse%2C%22buttons%22%3A%5B%5D%7D%5D&order=1&page=1"
    r = requests.get(url, headers= headers).json()

        #print(r.status_code) #verificar que la respuesta sea 200 
        #print(type(r)) que sea diccionario
        #print(r.keys()) 
    data = r["results"]


    for item in data:
        titulo = item.get("titulo")
        comuna = item.get("comuna")
        tipo_propiedad = item.get("tipoPropiedad")
        uso = item.get("tipoOperacion")
        superficie= item.get("superficie")
        superficie = " a ".join(map(str, superficie))


        dormitorios= item.get("dormitorios")
        dormitorios = " a ".join(map(str, dormitorios))

        bannos = item.get("bannos")
        bannos = " a ".join(map(str, bannos))

        precios = item.get("precios", []) 
        precios_dict = {p.get("prefix"): p.get("value") for p in precios} # junta prefijo con valor

        precio_uf = precios_dict.get("UF") 
        precio_pesos = precios_dict.get("$")

        viviendas.append((titulo, comuna, tipo_propiedad, uso, superficie, dormitorios, bannos, precio_uf, precio_pesos))

        df = pd.DataFrame(viviendas, columns=['Titulo','Comuna', 'Tipo propiedad', 'Uso', 'Superficie', 'Dormitorios', 'Baños', 'Precio UF', 'Precio pesos'])

            
        df.to_csv(f"depto_toctoc_req_{fecha}.csv", index=False)




