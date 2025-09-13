from pickle import TRUE
from selenium.webdriver.common.bidi.browser import Browser
from instagramUserInfo import username, password
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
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
        
        time.sleep(5)

    
    def getFollowers(self):
        self.browser.get("https://www.instagram.com/yakupnavruz_/")
        time.sleep(5)
        etkileşim = self.browser.find_element(By.XPATH, '//a[contains(@href, "/followers/")]').click()
        time.sleep(5)

        # Tüm takipçi linklerini seç
        followers = self.browser.find_elements(By.CSS_SELECTOR, 'a._a6hd')
        followersCount = len(followers)

        action = webdriver.ActionChains(self.browser)
        while True:
            etkileşim.click()
            action.key_down(Keys.SPACE).key_up(Keys.SPACE).perform
            time.sleep(2)

            newCount = len(followers)

            if followersCount != newCount:
                pass
            else:
                break

        time.sleep(20)
        for f in followers:
            # Kullanıcı adını alma
            username = f.text.strip()
            if not username:
                try:
                    username = f.find_element(By.CSS_SELECTOR, 'span._ap3a').text.strip()
                except:
                    continue  # Eğer yoksa bu linki atla

            # Linki al
            profile_link = f.get_attribute("href") 
            print(f"Kullanıcı Adı: {username:<20} | Profil Linki: {profile_link}")



if __name__ == "__main__":
    insta = Instagram(username, password)
    insta.signIn()
    insta.getFollowers()


    input("Tarayıcıyı kapatmak için Enter'a bas...")





        
