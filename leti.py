from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
import time

# Configurações do navegador
options = Options()
options.headless = False 

# Iniciando o navegador
navegador = webdriver.Chrome(options=options)
navegador.get("https://docs.google.com/forms/d/e/1FAIpQLSe1kM6GuDUR34BcH88YdKuiCcjCQVevFWhElbNLtsoBHGob2A/viewform?usp=dialog")

# Espera a página carregar
time.sleep(4)

# Encontrar o campo de busca 
campos =  navegador.find_elements(By.CLASS_NAME, "whsOnd")

campos[0].send_keys("Letícia de Almeida")

campos[1].send_keys("leticiaalmeida.com")

time.sleep(8)

# Fechar o navegador
navegador.quit()