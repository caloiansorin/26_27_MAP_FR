import requests
import re
import string
from bs4 import BeautifulSoup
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
    pret = continut_html.find("p", "product-new-price")
    if pret is None:
        print("Pretul nu a fost gasit")
        return None
    else:
        pret = pret.find(string=True, recursive=False)
        pret_numeric = int(re.sub(pattern=r"\D", repl="", string=pret))
        print("Pretul (numeric) este: ", pret_numeric) # aici returneaza un integer
        #print("Pretul este: ", pret.text) # dar aici returneaza un string
        return pret_numeric

def verificare_pret(pret_referinta, pretul_actual=preluare_info(adresa_produs)):
    if pretul_actual < pret_referinta:
        print("Pretul a scazut")
    else:
        print("Pretul nu s-a modificat")

def trimite_email(email_destinatar, subiect, continut):
    mesaj = MIMEText(continut, "plain", "utf-8")
    mesaj["Subject"] = subiect
    mesaj["From"] = str(email_expeditor)
    mesaj["To"] = email_destinatar
    with smtplib.SMTP_SSL("smtppro.zoho.eu", port=465) as conexiune:
        conexiune.login(str(email_expeditor), str(parola))
        conexiune.send_message(mesaj)
    return True
    
trimite_email(email_destinatar, "Pretul a scazut", "Pretul produsului este: [pretul_actual]")
#verificare_pret(PRET_REFERINTA, preluare_info(adresa_produs))
