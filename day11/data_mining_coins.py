from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.support.ui import WebDriverWait  # WebDriverWait için
from selenium.webdriver.support import expected_conditions as EC  # Bekleme koşulları
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time
import os

# Geckodriver yolunu ayarla
driver_path = "/Users/yakupnavruz/Desktop/Python_EDU/gün11/geckodriver"

# Geckodriver dosyasının var olup olmadığını kontrol et
if not os.path.exists(driver_path):
    print(f"Hata: Geckodriver dosyası bulunamadı: {driver_path}")
    exit(1)

service = Service(driver_path)
driver = webdriver.Firefox(service=service)

# Coin listesi
coins = ["Bitcoin", "Ethereum", "XRP", "Tether", "Solana", "BNB", "USD Coin", "Dogecoin",
    "Cardano", "Avalanche", "Chainlink", "Sui", "Stellar", "Bitcoin Cash", "Hedera",
    "Wrapped Bitcoin", "Litecoin", "Polkadot", "Polygon", "Cosmos", "Algorand",
    "VeChain", "Tezos", "Filecoin", "Internet Computer", "Aave", "Uniswap", "Maker",
    "Synthetix", "Compound", "Yearn Finance", "PancakeSwap", "Curve DAO Token",
    "1inch", "Enjin Coin", "Decentraland", "The Sandbox", "Axie Infinity", "Flow",
    "Chiliz", "Immutable X", "Gala", "Theta Network", "Audius", "Livepeer", "Render Token",
    "Helium", "Stacks", "Arweave", "Kusama", "Remix"]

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
    except TimeoutException:
        # Eğer 15 saniye içinde element gelmezse bu blok çalışır
        print(f"{coin}: Değer bulunamadı! (Zaman aşımı)")
    except NoSuchElementException:
        print(f"{coin}: Element bulunamadı!")
    except Exception as e:
        print(f"{coin}: Beklenmeyen hata: {e}")

    # Yeni arama için ana sayfaya dön
    driver.get("https://duckduckgo.com")

# Tarayıcıyı kapat
try:
    time.sleep(5)
finally:
    driver.quit()
