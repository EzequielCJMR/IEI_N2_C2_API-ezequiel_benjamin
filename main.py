import requests
from auxiliares import url_productos, url_ventas


for url in (url_productos, url_ventas):
    respuesta = requests.get(url, timeout=20)
    if respuesta:
        print(f"\n{respuesta.status_code}")
        print(f"\n{respuesta.headers}")
        print(f"\n{respuesta.content}")
        print(f"\n{respuesta.json()}")
    else:
        respuesta.raise_for_status()

