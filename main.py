from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from fake_useragent import UserAgent
import time

options = Options()
options.add_experimental_option('useAutomationExtension', False)
options.add_experimental_option('excludeSwitches', ['enable-automation'])
options.add_experimental_option(
'prefs', {'profile.managed_default_content_settings.media_stream': 2}
)
options.add_argument('--start-maximized')
options.add_argument('--disable-infobars')
#options.add_argument('--disable-extensions')
options.add_argument('--disable-dev-shm-usage')
options.add_argument('--no-sandbox')
options.add_argument('--window-size=1920,1200')
options.add_argument('--start-fullscreen')
options.add_argument('--mute-audio')
options.add_extension('./ublock.crx')
options.add_argument('--blink-settings=imagesEnabled=false')
options.add_argument('--disable-notifications')
options.add_argument(
'--disable-features=PreloadMediaEngagementData,MediaEngagementBypassAutoplayPolicies'
)
options.add_argument('--autoplay-policy=user-required')
ua = UserAgent()
user_agent = ua.random
options.add_argument(f"user-agent={user_agent}")

monpilote = webdriver.Chrome(options=options)
print('Chrome démarré')

monpilote.get('https://www.ikea.com/fr/fr/')
print('Navigue')


monbouton = WebDriverWait(monpilote, timeout=10).until(expected_conditions.element_to_be_clickable((By.XPATH,'//*[@id="onetrust-accept-btn-handler"]')))
time.sleep(1)
monbouton.click()
print('cookie')

monbouton = WebDriverWait(monpilote, timeout=3).until(expected_conditions.element_to_be_clickable((By.XPATH,'//*[@id="ikea-search-input"]')))
monbouton.click()
print('loupe')

produit = 'bureau'

mazone = monpilote.find_element(By.XPATH,'//*[@id="ikea-search-input"]')

mazone.send_keys(produit)
mazone.send_keys(Keys.ENTER)


#//*[@id="product-list"]/div[2]/div/div[1]/div[1]/a/img[2]
#//*[@id="product-list"]/div[2]/div/div[2]/div[1]/a/img[2]
#//*[@id="product-list"]/div[2]/div/div[3]/div[1]/a/img[2]


listproduit = WebDriverWait(monpilote, timeout=5).until(expected_conditions.presence_of_all_elements_located ((By.XPATH, '//*[@id="product-list"]/div[2]/div/div')))

print(f"Nombre de produits trouvés : {len(listproduit)}")


listnoms = WebDriverWait(monpilote, timeout=5).until(expected_conditions.presence_of_all_elements_located ((By.XPATH, '//*[@id="product-list"]/div[2]/div/div[*]/div[2]/a/div/div[1]/h3/span[1]/span'))) 
a = []
for x in listnoms:
  nom = x.text
  print(nom)
  if nom != "" :
   r = [nom]
  a.append(nom)

print(a)


listprix = WebDriverWait(monpilote, timeout=5).until(expected_conditions.presence_of_all_elements_located ((By.XPATH, '//*[@id="product-list"]/div[2]/div/div[*]/div[2]/a/div/div[2]/div/div/span/span[1]/span[1]/span'))) 
b = []
for x in listprix:
  prix = x.text
  print(prix)
  if prix != "" :
     r = [prix]
  b.append(prix)

print(b)


c = []
c.append(['Nom', 'Prix'])

for i in range(len(a)):
  if i < len(b):
    ligne = [a[i], b[i]]
    c.append(ligne)

print(f"Fusion terminée : {len(c)-1} produits prêts.")


import csv
nom_fichier = "emma_djellouli.csv"

with open(nom_fichier, "w", encoding="utf-8", newline="") as fichier:
    ecrivain = csv.writer(fichier, delimiter=",")
    ecrivain.writerows(c)

print("Fichier enregistré")

input("Presser une touche pour quitter...")