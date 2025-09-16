from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium import webdriver
import time
from xUserInfo import mail, password

class X:
    def __init__(self, mail, password):
        self.browser = webdriver.Chrome()
        self.mail = mail
        self.password = password
        self.wait = WebDriverWait(self.browser, 15)  # Bekleme objesi

    def logIn(self):
        self.browser.get("https://x.com/i/flow/login?lang=tr")

        # Mail / kullanıcı adı inputu
        mailInput = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'input[name="text"]')))
        mailInput.send_keys(self.mail)

        # "İleri" butonuna tıkla
        nextPage = self.wait.until(EC.element_to_be_clickable((By.XPATH, '//span[text()="İleri"]/ancestor::button')))
        nextPage.click()

        # Şifre veya telefon adımı
        while True:
            try:
                # Şifre inputu gelirse
                passwordInput = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'input[name="password"]')))
                passwordInput.send_keys(self.password)
                passwordInput.send_keys(Keys.ENTER)
                time.sleep(3)
                break  # login tamamlandı, döngüden çık
            except:
                # Telefon / ek doğrulama inputu gelirse
                try:
                    xID = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'input[data-testid="ocfEnterTextTextInput"]')))
                except:
                    xID = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'input[name="text"]')))
                
                time.sleep(2)
                xID.send_keys("@corap_p63099")
                time.sleep(2)

                # "İleri" butonuna tıkla
                enterance = self.wait.until(EC.element_to_be_clickable((By.XPATH, '//span[text()="İleri"]/ancestor::button')))
                enterance.click()
                time.sleep(5)

    def searchHashtag(self, hashtag, scroll_count=3):
        # Explore sayfasına git
        explore_btn = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'a[data-testid="AppTabBar_Explore_Link"]')))
        explore_btn.click()

        # Search input
        searchInput = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'input[data-testid="SearchBox_Search_Input"]')))
        searchInput.send_keys(hashtag)
        searchInput.send_keys(Keys.ENTER)

        # Latest tab
        latest_tab = self.wait.until(EC.element_to_be_clickable((By.XPATH, '//span[text()="Latest"]')))
        latest_tab.click()
        time.sleep(2)

        # Scroll
        for _ in range(scroll_count):
            self.browser.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(3)  # sayfanın yüklenmesi için bekle

        # Tweetleri seç ve yazdır
        tweet_divs = self.browser.find_elements(By.CSS_SELECTOR, 'div[data-testid="tweetText"]')

        for tweet_div in tweet_divs:
            tweet_text = tweet_div.text

            try:
                user_name = tweet_div.find_element(By.CSS_SELECTOR, 'div[data-testid="User-Name"] span.css-1jxf684').text
            except:
                user_name = "Bilinmiyor"

            try:
                handle = tweet_div.find_element(By.CSS_SELECTOR, 'div[data-testid="User-Name"] span.css-1jxf684 + span').text
            except:
                handle = "Bilinmiyor"

            print(f"Kullanıcı Adı: {user_name}")
            print(f"Kullanıcı Handle: {handle}")
            print(f"Tweet Metni: {tweet_text}")
            print("-" * 50)



if __name__ == "__main__":
    twit = X(mail, password)
    twit.logIn()
    twit.searchHashtag("python", scroll_count=3)
    input("Tarayıcıdan çıkmak için Enter'a basın: ")
