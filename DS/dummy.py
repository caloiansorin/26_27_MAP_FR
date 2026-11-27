import requests
from bs4 import BeautifulSoup

# URL-ul paginii pe care dorim să o analizăm
url = "https://www.emag.ro/laptop-lenovo-thinkpad-x1-carbon-gen-14-aura-edition-cu-procesor-intelr-coretm-ultra-7-355-pana-la-4-70ghz-14-wuxga-ips-touch-32gb-ram-1tb-ssd-intelr-graphics-windows-11-pro-black-21v700ggri/pd/DJ3ZT27BM/"

# Trimitem o cerere HTTP GET către site
response = requests.get(url)

# Verificăm dacă pagina s-a încărcat cu succes (cod 200)
if response.status_code == 200:
    # Parsăm codul HTML folosind BeautifulSoup
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Găsim toate elementele HTML care conțin citate (clasa 'quote')
    quotes_list = soup.find_all('div', class_='quote')
    
    print(f"--- Citate extrase de pe {url} ---\n")
    
    # Parcurgem fiecare citat și extragem textul și autorul
    for index, item in enumerate(quotes_list, 1):
        text = item.find('span', class_='text').get_text()
        author = item.find('small', class_='author').get_text()
        
        print(f"{index}. {text}")
        print(f"   Autor: {author}\n")
else:
    print(f"Eroare la conectare: {response.status_code}")
