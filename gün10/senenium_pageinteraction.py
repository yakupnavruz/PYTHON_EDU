from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://github.com/search")

wait = WebDriverWait(driver, 10)

# Arama kutusunu bul
searchInput = wait.until(
    EC.presence_of_element_located((By.CSS_SELECTOR, 'input[aria-label="Search GitHub"]'))
)

# "python" yaz ve Enter'a bas
searchInput.send_keys("python")
searchInput.send_keys(Keys.ENTER)

# Sonuçların yüklenmesini bekle
results = wait.until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "ul.repo-list li a"))
)

# İlk 5 repo adını yazdır
for repo in results[:5]:
    print(repo.text)

driver.quit()
