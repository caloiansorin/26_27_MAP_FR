import os
import re
import smtplib
from email.mime.text import MIMEText
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from requests import Response
import requests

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
    
    # 1. Extragem denumirea produsului
    titlu_tag = continut_html.find("h1", class_="page-title")
    if titlu_tag:
        denumire = titlu_tag.get_text(strip=True)
    else:
        denumire = "Produs eMAG"
        
    print("Produsul găsit: ", denumire)
    
    # 2. Extragem vânzătorul
    # Pe eMAG, numele vânzătorului este de obicei în interiorul unui element legat de 'vendor'
    vanzator_tag = continut_html.find("a", class_="vendor-name") or continut_html.find(class_="product-brand-name")
    if vanzator_tag:
        vanzator = vanzator_tag.get_text(strip=True)
    else:
        # Dacă nu găsește un element specific, verificăm după text sau setăm eMAG implicit
        vanzator = "eMAG (sau necunoscut)"
        
    print("Vânzătorul: ", vanzator)
    
    # 3. Extragem prețul
    pret_tag = continut_html.find("p", class_="product-new-price")
    if pret_tag is None:
        print("Pretul nu a fost gasit")
        return None, None, None
    
    text_pret = pret_tag.get_text(strip=True)
    print("Pretul extras este: ", text_pret)
    
    pret_curat = text_pret.replace(".", "").replace(",", ".")
    pret_numeric = float(re.sub(r"[^\d.]", "", pret_curat))
    print("Pretul numeric (float) este: ", pret_numeric)
    
    # Returnăm denumirea, prețul și vânzătorul
    return denumire, pret_numeric, vanzator

def trimite_email(email_destinatar, subiect, continut):
    mesaj = MIMEText(continut, "plain", "utf-8")
    mesaj["Subject"] = subiect
    mesaj["From"] = str(email_expeditor)
    mesaj["To"] = email_destinatar
    
    with smtplib.SMTP_SSL("smtppro.zoho.eu", port=465) as conexiune:
        conexiune.login(str(email_expeditor), str(parola))
        conexiune.send_message(mesaj)
    print("Emailul a fost trimis cu succes!")
    return True

def verificare_pret(pret_referinta, denumire, pretul_actual, vanzator):
    if pretul_actual is None:
        print("Nu se poate efectua verificarea deoarece prețul nu a fost preluat.")
        return

    if pretul_actual < pret_referinta:
        print("Pretul a scazut! Se trimite email...")
        continut_email = (
            f"Pretul produsului a scazut!\n\n"
            f"Produs: {denumire}\n"
            f"Vanzator: {vanzator}\n"
            f"Pret actual: {pretul_actual} Lei\n"
            f"Pret referinta: {pret_referinta} Lei"
        )
        trimite_email(email_destinatar, f"A scazut pretul pentru: {denumire[:30]}...", continut_email)
    else:
        print("Pretul nu s-a modificat (sau a crescut). Nu se trimite email.")

# Apelul funcțiilor (preluăm toate cele 3 valori returnate)
nume_produs, pret_curent, nume_vanzator = preluare_info(adresa_produs)
verificare_pret(PRET_REFERINTA, nume_produs, pret_curent, nume_vanzator)
