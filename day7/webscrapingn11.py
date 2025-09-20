import requests
from bs4 import BeautifulSoup

url = "https://www.n11.com/bilgisayar/dizustu-bilgisayar"
headers = {
    "User-Agent": "User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.0 Safari/605.1.15"
}

html = requests.get(url, headers=headers).content
soup = BeautifulSoup(html, "lxml")   # hızlı ve sağlam parser
print(len(soup.select("ul#listingUl li.column")))


# Ürün listesi UL
listing_ul = soup.find("ul", {"id": "listingUl"})
if not listing_ul:
    print("Ürün listesi bulunamadı!")
    exit()

liste = soup.select("ul#listingUl li.column")


for li in liste:
    # Başlık + link + fiyat
    span_tag = li.find("span", class_="newPrice")
    if not span_tag:  # ürün değilse atla
        continue

    title = span_tag.get("title", "Başlık Yok").strip()
    link = span_tag.get("data-href", "Link Yok")
    price = span_tag.get_text(strip=True)

    # Resim
    img_tag = li.find("img", class_="cardImage")
    if img_tag:
        imageurl = (
            img_tag.get("data-images")
            or img_tag.get("data-src")
            or img_tag.get("src")
            or "Resim Yok"
        )
    else:
        imageurl = "Resim Yok"

    print(f"Title: {title}\nLink: {link}\nImage URL: {imageurl}\nPrice: {price}\n")  