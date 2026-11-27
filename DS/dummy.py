import requests
from bs4 import BeautifulSoup

url = 'https://www.emag.ro/laptop-lenovo-thinkpad-x1-carbon-gen-14-aura-edition-cu-procesor-intelr-coretm-ultra-7-355-pana-la-4-70ghz-14-wuxga-ips-touch-32gb-ram-1tb-ssd-intelr-graphics-windows-11-pro-black-21v700ggri/pd/DJ3ZT27BM/'

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

response = requests.get(url, headers=headers)

# Verificăm codul de stare
if response.status_code == 200:
    soup = BeautifulSoup(response.text, 'html.parser')
    # Aici extragi datele dorite
    print("Pagină descărcată cu succes!")
elif response.status_code == 410:
    print(b"Eroare 410: Pagina a fost stersa definitiv sau produsul nu mai exista.")
elif response.status_code == 403:
    print("Eroare 403: Acces interzis. eMAG blochează cererile automate (trebuie să folosești User-Agent).")
else:
    print(f"A apărut o eroare neașteptată. Cod status: {response.status_code}")
