
# https://es.wikipedia.org/wiki/Wikipedia:Art%C3%ADculo_destacados
# https://es.wikipedia.org
#  ejemplo de web scraping con requests y BeautifulSoup
import requests
from bs4 import BeautifulSoup

url = "https://es.wikipedia.org/wiki/Wikipedia:Art%C3%ADculo_destacado"

response = requests.get(url)
soup = BeautifulSoup(response.content, "html.parser")
print(soup)


# Selecciona todos los enlaces dentro del contenido principal
links = soup.select("#mw-content-text a")

resultados = []
    
for link in links[0:10]:
    href = link.get("href", "")
    texto = link.text.strip()
    print (href, texto) 

    # Filtramos solo artículos reales (/wiki/Nombre) sin ":"
    if href.startswith("/wiki/") and ":" not in href and texto:
        resultados.append(texto)
        print(resultados)

for r in resultados:
    print(r)


