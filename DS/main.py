import requests
from bs4 import BeautifulSoup

adresa_produs = "https://www.emag.ro/laptop-lenovo-thinkpad-x1-carbon-gen-14-aura-edition-cu-procesor-intelr-coretm-ultra-7-355-pana-la-4-70ghz-14-wuxga-ips-touch-32gb-ram-1tb-ssd-intelr-graphics-windows-11-pro-black-21v700ggri/pd/DJ3ZT27BM/"

def preluare_info(url):
    antet_cerere: dict[str, str] = {"User-Agent": "Mozilla/5.0"}
    raspuns_server: Response = requests.get(url, headers=antet_cerere, timeout=15)
    raspuns_server.raise_for_status()
    continut_html = BeautifulSoup(raspuns_server.text, 'html.parser')
    pret = continut_html.find("p", "product-new-price")
    if pret is None:
        print("Pretul nu a fost gasit")
        return None
    else:
        return pret

print(preluare_info(adresa_produs))
