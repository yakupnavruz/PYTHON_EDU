import numpy as np
import pandas as pd


# ----------------------
# DATA
# ----------------------

data_num = [20,30,40,50]        # Sayısal veri listesi
data_letters = ["a","b","c","d"] # Harf listesi
data_scalar = 5                  # Tek bir sayı
data_dict = {
    "a": 1,
    "b": 2,
    "c": 3
}                                 # Sözlük veri
data_random_numbers = np.random.randint(10,100,6)  # 10-99 arasında 6 rastgele sayı
data_array = np.arange(10,100,12)                  # 10'dan 100'e 12 adım aralıkla array


# ----------------------
# PANDAS SERIES OLUŞTURMA
# ----------------------

pansas_series_num = pd.Series(data_num)           # Listeyi Series'e çevirir
pansas_series_lett = pd.Series(data_letters)      # Harf listesi Series
pandas_series_scalar = pd.Series(data_scalar, [0,1,2,3])  # Scalar’ı tüm indexlere uygular
pandas_series_dict = pd.Series(data_dict)         # Sözlüğü Series’e çevirir, key → index
pandas_series1 = pd.Series(data_num, data_letters) # index olarak harfler, value olarak sayılar
pandas_series_random = pd.Series(data_random_numbers) # rastgele sayılar Series
pandas_series_array = pd.Series(data_array)      # NumPy array Series


# ----------------------
# PRINT CALL
# ----------------------
print(pansas_series_num)      # 0:20, 1:30, 2:40, 3:50
print(pansas_series_lett)     # 0:a, 1:b, 2:c, 3:d
print(pandas_series_scalar)   # 0:5, 1:5, 2:5, 3:5
print(pandas_series_dict)     # a:1, b:2, c:3
print(pandas_series1)         # a:20, b:30, c:40, d:50
print(pandas_series_random)   # 6 rastgele sayı
print(pandas_series_array)    # 10,22,34,... array değerleri

print("-----------------------------------------------------\n")


# ----------------------
# INDEXLEME
# ----------------------

# Not:
# .iloc[] → index (pozisyon) bazlı arama
# .loc[]  → key/etiket bazlı arama
# .reindex([]) → key bazlı arama, olmayanları NaN döndürür

result = pandas_series1.iloc[0]             # Pozisyon 0 → a:20
result1 = pandas_series1.iloc[-1]           # Son eleman → d:50
result2 = pandas_series1.iloc[:2]           # İlk iki eleman → a,b
result3 = pandas_series1.iloc[-2:]          # Son iki eleman → c,d
result4 = pandas_series1.loc["a"]           # Etiket 'a' → 20
result5 = pandas_series1.loc[["a","c"]]     # Etiket listesi → a:20, c:40
result6 = pandas_series1.reindex(["a","c","e"]) # e yok → NaN
result7 = pandas_series1.loc[pandas_series1 == 30] # Value 30 → b:30


print(result)
print(result1)
print(result2)
print(result3)
print(result4)
print(result5)
print(result6)
print(result7)

print("-----------------------------------------------------\n")


# ----------------------
# SERİS ÖZELLİKLERİ VE OPERASYONLAR
# ----------------------

result8 = pandas_series1.ndim                 # Boyut sayısı → 1
result9 = pandas_series1.dtype                # Veri tipi → int64
result10 = pandas_series1.shape               # Shape → (4,)
result11 = pandas_series1.sum()               # Toplam → 20+30+40+50=140
result12 = pandas_series1.max()               # Maksimum → 50
result13 = pandas_series1.min()               # Minimum → 20
result14 = pandas_series1 + pandas_series1   # Eleman eleman toplama → 40,60,80,100
result15 = pandas_series1 + 50                # 50 ekle → 70,80,90,100
result16 = np.sqrt(pandas_series1)            # Karekök → sqrt(20), sqrt(30), ...
result17 = pandas_series1 >= 50               # Koşul → a,b,c,d>=50 → [False, False, False, True]
result18 = pandas_series1 % 2 == 0            # Çift sayı kontrolü → True/False


print(result8)
print(result9)
print(result10)
print(result11)
print(result12)
print(result13)
print(result14)
print(result15)
print(result16)
print(result17)
print(result18)

print("-----------------------------------------------------\n")


# ----------------------
# İKİ SERIES TOPLAMA ÖRNEĞİ
# ----------------------

opel2018 = pd.Series([10,20,30,40], ["astra","corsa","mokka", "insignia"])
opel2019 = pd.Series([10,20,30,40], ["astra","mokka","corsa", "grandland"])

total = opel2018 + opel2019       # Ortak indexleri toplar, olmayanlar NaN
print(total)  


print("-----------------------------------------------------\n")