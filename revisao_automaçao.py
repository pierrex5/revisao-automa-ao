import os
import csv
import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import pyautogui
import time
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

if not os.path.exists("Relatorios"):
    os.mkdir("Relatorios")

resposta = requests.get("https://books.toscrape.com/") 
site = BeautifulSoup(resposta.text, "html.parser")
titulo = site.find("h1").text


with open("Relatorios/relatorio.csv" , "w" , newline="") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow(["Título"])
    escritor.writerow([titulo])


options = webdriver.ChromeOptions()
options.headless = False


navegador = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)


navegador.get("https://docs.google.com/forms/d/e/1FAIpQLSe1kM6GuDUR34BcH88YdKuiCcjCQVevFWhElbNLtsoBHGob2A/viewform?usp=dialog")


time.sleep(2)


campos = navegador.find_elements(By.CLASS_NAME, "whsOnd")


campos[0].send_keys(titulo)
botao = navegador.find_element(By.CLASS_NAME,"NPEfkd")
botao.click()

time.sleep(3)

