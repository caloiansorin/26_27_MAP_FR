import re
from bs4 import BeautifulSoup
import requests
from requests import Response
from dotenv import load_dotenv
import os
import smtplib
from email.mime.text import MIMEText

load_dotenv()
email_expeditor = os.getenv("EMAIL_EXPEDITOR")
email_destinatar = os.getenv("EMAIL_DESTINATAR")
parola = os.getenv("APP_PASS")

adresa_produs = "https://www.emag.ro/laptop-lenovo-thinkpad-x1-carbon-gen-14-aura-edition-cu-procesor-intelr-coretm-ultra-7-355-pana-la-4-70ghz-14-wuxga-ips-touch-32gb-ram-1tb-ssd-intelr-graphics-windows-11-pro-black-21v700ggri/pd/DJ3ZT27BM/"
PRET_REFERINTA = 15000

def preluare_info(url):
    antet_cerere: dict[str, str] = {"User-Agent": "Mozilla/5.0"}
    raspuns_server: Response = requests.get(url, headers=antet_cerere, timeout=15)
    raspuns_server.raise_for_status()
    
    continut_html = BeautifulSoup(raspuns_server.text, 'html.parser')
    pret_tag = continut_html.find("p", class_="product-new-price")
    
    if pret_tag is None:
        print("Pretul nu a fost gasit")
        return None
    
    text_pret = pret_tag.get_text(strip=True) # Exemplu: "15.999,99 Lei"
    print("Pretul extras este: ", text_pret)
    
    # Curățăm textul pentru a păstra doar cifrele, punctul sau virgula
    # Dacă eMAG folosește virgulă pentru zecimale (ex: ,99), o putem transforma în punct pentru a converti în float
    pret_curat = text_pret.replace(".", "").replace(",", ".")
    pret_numeric = float(re.sub(r"[^\d.]", "", pret_curat))
    
    print("Pretul numeric (float) este: ", pret_numeric)
    
    return pret_numeric

def verificare_pret(pret_referinta, pretul_actual):
    if pretul_actual is None:
        print("Nu se poate efectua verificarea deoarece prețul nu a fost preluat.")
        return

    if pretul_actual < pret_referinta:
        print("Pretul a scazut")
    else:
        print("Pretul nu s-a modificat (sau a crescut)")

# Apelul corect al funcțiilor
pret_curent = preluare_info(adresa_produs)
verificare_pret(PRET_REFERINTA, pret_curent)

def trimite_email(email_destinatar, subiect, continut):
    mesaj = MIMEText(continut, "plain", "utf-8")
    mesaj["Subiect"] = subiect
    mesaj["From"] = str(email_expeditor)
    mesaj["To"] = email_destinatar
    with smtplib.SMTP_SSL("smtppro.zoho.eu", port=465) as conexiune:
        conexiune.login(str(email_expeditor), str(parola))
        conexiune.send_message(mesaj)
    return True
    
trimite_email(email_destinatar, "Hello World", "Testez corpul acestui email")
