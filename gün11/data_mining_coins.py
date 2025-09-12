from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.support.ui import WebDriverWait  # WebDriverWait için
from selenium.webdriver.support import expected_conditions as EC  # Bekleme koşulları
import time

# Geckodriver yolunu ayarla
driver_path = "/Users/yakupnavruz/Desktop/Python_EDU/gün11/geckodriver"
service = Service(driver_path)
driver = webdriver.Firefox(service=service)

# Coin listesi
coins = ["Bitcoin", "Ethereum", "Dogecoin", "Solana", "Cardano",
         "Ripple", "Litecoin", "Polkadot", "Avalanche", "Shiba Inu"]

driver.get("https://duckduckgo.com")

for coin in coins:
    # Arama kutusunu bul
    search_box = driver.find_element(By.NAME, "q")
    search_box.clear()  # önceki aramayı temizle
    search_box.send_keys(f"{coin} to USD")
    search_box.send_keys(Keys.RETURN)

    # --------------------------
    # Önemli kısım: Belirli bir element gelene kadar bekleme
    # --------------------------
    try:
        # Burada 15 saniyeye kadar bekleyecek, element gelirse hemen devam eder
        el = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.ID, "zci--cryptocurrency-amount-right"))
        )
        # Element geldiğinde değerini al
        value = el.get_attribute("value")
        print(f"{coin}: {value} USD")
    except:
        # Eğer 15 saniye içinde element gelmezse bu blok çalışır
        print(f"{coin}: Değer bulunamadı!")

    # Yeni arama için ana sayfaya dön
    driver.get("https://duckduckgo.com")

# Tarayıcıyı kapat
time.sleep(5)
driver.quit()
