import numpy as np



 # 1) NUMPY İLE RASTGELE NOT ÜRETME

np.random.seed(42) 
# Rastgelelik için sabit bir başlangıç noktası belirler

notlar = np.random.randint(0, 101, size=10) 
# 0 ile 100 arasında 10 rastgele not üretir

print("Notlar:", notlar)

# 2) İSTATİSTİKSEL HESAPLAMALAR

print("Ortalama Not:", np.mean(notlar))
# Notların ortalamasını hesaplar

print("Maximum Not:", np.max(notlar))
# Notların maksimum değerini bulur

print("Minimum Not:", np.min(notlar))
# Notların minimum değerini bulur

print("standard Sapma:", np.std(notlar))

# Notların standart sapmasını hesaplar

#3) ORTALAMA ÜSTÜ VE ALTINDAKİ NOTLARI BULMA

ortalama_not = np.mean(notlar)
# Notların ortalamasını tekrar hesaplar

ust_notlar = notlar[notlar > ortalama_not]
# Ortalamanın üzerindeki notları seçer
alt_notlar = notlar[notlar < ortalama_not]
# Ortalamanın altındaki notları seçer

print("Ortalamanın Üstündeki Notlar:", ust_notlar)
print("Ortalamanın Altındaki Notlar:", alt_notlar)



#4) GEÇTİİ KALDI BİLGİSİ

gecenler = notlar[notlar >= 50]
# 50 ve üzerindeki notları seçer
kalanlar = notlar[notlar < 50]
# 50'nin altındaki notları seçer

print("Geçenler:", gecenler)
print("Kalanlar:", kalanlar)
print("Geçenlerin Sayısı:", len(gecenler))
print("Kalanların Sayısı:", len(kalanlar))





