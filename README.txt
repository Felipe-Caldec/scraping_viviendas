En este proyecto se realiza web scraping con Selenium para 7 portales inmobiliarios.
Se obtiene información de la ubicación, cantidad de dormitorios y baños, metros cuadrados y precio de las viviendas.
Posteriormente, se hace un proceso de limpieza y estandarización de los datos partiendo por la 
estandarización de los precios, ya que en algunos portales están en UF y otros en pesos. Para ello nos
conectamos a la API de mindicador.cl donde obtenemos el valor de la UF actual y lo dividimos por el valor 
en pesos. Cada portal tiene su forma particular de mostrar la información por lo que el proceso de limpieza
varia en cada portal, sin embargo, algunos son similares pudiendo reciclar código haciendo los ajustes
correspondientes. En algunos portales los precios no son estándar, es decir, algunas viviendas traen el valor
en UF y otras en pesos, para esos casos se establece 1.000.000 como valor discriminante para identificar si 
el precio esta en UF (valores menores a 1.000.000) o pesos (valores mayores a 1.000.000)