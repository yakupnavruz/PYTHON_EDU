html_doc = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
     <title>Document</title>
</head>
<body>
    <div class="grup1">
         <h1 style="color:blue;"ıd="baslik">
            BTK Akademi Eğitimlerine Hoşgeldiniz! 
        </h1>
        <ul>
            <li>menü1</li>
            <li>menü2</li>
        </ul>
     </div>

    <div class="grup2">
        <h1>
            NABER

        </h1> <ul>
            <li>menü1</li>
            <li>menü2</li>
        </ul>
    </div>
</body>
</html>   """


# pip3 install beautifulsoup4
#beautifulsoup kütüphanesi html ve xml 
# dosyalarını parse etmek için kullanılır.
# HTML dosyalarını parçalayarak içindeki
# verilere kolayca erişmeyi sağlar.
# Web scraping işlemlerinde sıkça kullanılır.
# HTML etiketlerini ve yapısını anlamak
# için kullanılır.
# HTML belgelerini ağaç yapısına dönüştürür.
# HTML belgelerindeki verileri çıkarmak
# için kullanılır.

from bs4 import BeautifulSoup

soup = BeautifulSoup(html_doc, "html.parser")
result = soup.find_all()
result = soup.body
print(result)