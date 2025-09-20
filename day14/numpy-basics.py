import numpy as np


result0 = np.array([1,3,5,7,9])       # Normal array oluşturma (tek boyutlu)
result1 = np.arange(1,9)              # 1’den 9’a kadar (9 hariç) ardışık sayılar
result2 = np.arange(10,100,3)         # 10’dan 100’e kadar 3’er artarak sayılar
result3 = np.zeros(10)                # 10 elemanlı, sadece 0’lardan oluşan dizi
result4 = np.ones(10)                 # 10 elemanlı, sadece 1’lerden oluşan dizi
result5 = np.linspace(0,10,5)         # 0 ile 10 arasında 5 eşit parçaya bölünmüş sayı
result6 = np.linspace(0,5,5)          # 0 ile 5 arasında 5 eşit parçaya bölünmüş sayı
result7 = np.random.randint(0,10)     # 0-9 arası tek rastgele tam sayı
result8 = np.random.randint(20)       # 0-19 arası tek rastgele tam sayı
result9 = np.random.randint(1,10,3)   # 1-9 arası 3 rastgele tam sayı (array döner)
result10 = np.random.rand(5)          # 0-1 arası 5 rastgele ondalıklı sayı
result11 = np.random.randn(10)        # Normal dağılıma göre 10 rastgele sayı

result12 = np.arange(50)              # 0’dan 49’a kadar ardışık sayılar
result13 = result12.reshape(5,10)     # 50 sayıyı (5x10) matris şeklinde düzenle
result14 = result13.sum(axis=1)       # Satırların toplamı (her satır ayrı ayrı toplanır)
result15 = result13.sum(axis=0)       # Sütunların toplamı (her sütun ayrı ayrı toplanır)
result16 = np.eye(5)                  # 5x5 birim matris (köşegen 1, diğerleri 0)
result17 = np.full((3,3), 7)          # 3x3 boyutunda, içi 7 ile doldurulmuş matris
result18 = np.arange(0,1,0.1)         # 0’dan 1’e kadar 0.1 adımlarla sayı dizisi
result19 = np.random.choice([2,4,6,8], 3)  # Belirtilen değerlerden rastgele 3 seçim
np.random.seed(42)                    # Rastgelelik için sabit seed (her çalıştırmada aynı sonuç)

arr = np.array([1,2,3,4,5,6,7,8,9])   # İstatistiksel örneklerde kullanılacak dizi
result20 = arr.mean()                 # Ortalama
result21 = arr.std()                  # Standart sapma
result22 = arr.var()                  # Varyans
result23 = np.median(arr)             # Medyan (ortanca değer)

result24 = arr.shape                  # Dizinin boyutu (satır, sütun bilgisi)
result25 = arr.ndim                   # Kaç boyutlu olduğunu verir
result26 = arr.size                   # Toplam eleman sayısı
result27 = arr.dtype                  # Veri tipi

result28 = arr.reshape(3,3)           # Diziyi 3x3 matris yap
result29 = arr.reshape(-1, 3)         # Boyutu otomatik ayarla, 3 sütunlu hale getir
result30 = arr.flatten()              # Çok boyutlu diziyi tek boyuta çevir
result31 = np.concatenate([arr, arr]) # İki diziyi birleştirme
result32 = np.split(arr, 3)           # Diziyi 3 eşit parçaya ayırma

result33 = arr > 5                    # 5’ten büyük olanlar için True/False maskesi
result34 = arr[arr > 5]               # 5’ten büyük olan elemanları getir (filtreleme)




