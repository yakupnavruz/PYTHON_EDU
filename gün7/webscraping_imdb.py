import requests
from bs4 import BeautifulSoup

url = "https://www.imdb.com/chart/toptv/?ref_=nv_tvv_250"

#başlık bilgisi
header = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.0 Safari/605.1.15"
}


#içerik çekme işlemi
html = requests.get(url, headers=header).content

#html parse etme işlemi nedir:
#parse etme işlemi, bir veri yapısını veya formatını daha kolay işlenebilir bir forma dönüştürme işlemidir.
soup = BeautifulSoup(html, "html.parser")


#listeleme işlemi
liste =soup.find("ul", {"class":"ipc-metadata-list"}).find_all("li") 

for item in liste:
    film_adi = item.find("h3",{"class":"ipc-title__text"}).text
    puan = item.find("span",{"class":"sc-15ac7568-1"}).text
    print(f"Film Adı: {film_adi} - Puan: {puan}")




