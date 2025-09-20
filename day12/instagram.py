
from instagramUserInfo import username, password
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
import time



class Instagram:
    def __init__(self, username, password):
        self.browser = webdriver.Chrome()
        self.username = username
        self.password = password


    def signIn(self):
        self.browser.get("https://www.instagram.com/accounts/login/")

        time.sleep(3)

        mailInput = self.browser.find_element(By.XPATH, '//*[@id="loginForm"]/div[1]/div[1]/div/label/input')
        passwordInput = self.browser.find_element(By.XPATH,'//*[@id="loginForm"]/div[1]/div[2]/div/label/input')

        mailInput.send_keys(self.username)
        passwordInput.send_keys(self.password)
        passwordInput.send_keys(Keys.ENTER)
        
        time.sleep(10)


    def getFollowers(self):
        # Profil sayfasına git
        self.browser.get("https://www.instagram.com/yakupnavruz_/")
        time.sleep(10)  # Sayfanın yüklenmesi için bekle

        # Takipçiler popup'ını aç
        followers_button = WebDriverWait(self.browser, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//span[contains(text(),'takipçi')]"))
        )
        followers_button.click()
        time.sleep(5)

        # Scrollable div'i class ile bul
        dialog = WebDriverWait(self.browser, 10).until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "div.x6nl9eh.x1a5l9x9.x7vuprf.x1mg3h75.x1lliihq.x1iyjqo2.xs83m0k.xz65tgg.x1rife3k.x1n2onr6")
            )
        )

        followers_set = set()
        last_height = 0

        while True:
            # Scroll yap
            self.browser.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", dialog)
            time.sleep(5)  # Yeni takipçilerin yüklenmesi için bekle

            # Kullanıcı adlarını al
            followers = dialog.find_elements(By.CSS_SELECTOR, 'a._a6hd')
            for f in followers:
                username = f.text.strip()
                if username:
                    followers_set.add(username)

            # Scroll kontrolü
            new_height = self.browser.execute_script("return arguments[0].scrollHeight", dialog)
            if new_height == last_height:
                break
            last_height = new_height

        print(f"Toplam takipçi sayısı: {len(followers_set)}")
        print(followers_set)


    def followUser(self, username):
        self.browser.get("https://www.instagram.com/"+ username)
        time.sleep(2)
        followButton = self.browser.find_element(By.TAG_NAME,"button")
        
        if followButton.text != "Takip Et":
            followButton.click()
            time.sleep(2)
        else:
            print("Zaten takiptesin")



if __name__ == "__main__":
    insta = Instagram(username, password)
    insta.signIn()
    insta.getFollowers()
    insta.followUser("oguzhandrea")



    input("Tarayıcıyı kapatmak için Enter'a bas...")





        
