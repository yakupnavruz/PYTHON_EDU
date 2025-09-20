sayılar  = [1, 2, 3, 4, 5]

sayılar.append(6)         # Listeye 6 ekler
print(sayılar)            # Çıktı: [1, 2, 3, 4, 5, 6]
sayılar.remove(3)         # Listeden 3'ü çıkarır
sayılar.pop()             # Son elemanı çıkarır
print(sayılar)            # Çıktı: [1, 2, 4, 5]
sayılar.sort()            # Listeyi sıralar
print(sayılar)            # Çıktı: [1, 2, 4, 5]
sayılar.reverse()         # Listeyi tersine çevirir
print(sayılar)            # Çıktı: [5, 4, 2, 1]
print(sayılar.index(4))   # 4'ün indeksini verir, Çıktı: 1
print(sayılar.count(2))   # 2'nin kaç kez geçtiğini sayar, Çıktı: 1  

#------------------------------------------------------------------


# Demet (Tuple) - Değiştirilemez (Immutable) Veri Yapısı
demet = (1, 2, 3, 4, 5)
demet2 = (5, 6, 7, 8)


print(demet[0])            # Çıktı: 1
print(demet[1:4])          # Çıktı: (2,
print(len(demet))          # Çıktı: 5
print(3 in demet)          # Çıktı: True
# demet[0] = 10            # Hata: Demetler değiştirilemez
# print(demet - demet2)    # Hata: Demetler üzerinde çıkarma işlemi yapılamaz
print(demet + demet2)      # Çıktı: (1, 2, 3, 4, 5, 5, 6, 7, 8)
print(demet * 2)           # Çıktı: (1, 2, 3, 4, 5, 1, 2, 3, 4, 5)
print(demet.index(4))      # Çıktı: 3
print(demet.count(5))      # Çıktı: 1


#------------------------------------------------------------------
# Sözlük (Dictionary) - Anahtar-Değer Çiftleri

sözlük = {
    "ad": "Ahmet",
    "yaş": 30,
    "şehir": "İstanbul"
}


print(sözlük["ad"])             # Çıktı: Ahmet
print(sözlük.get("yaş"))        # Çıktı: 30
sözlük["meslek"] = "Mühendis"   # Yeni anahtar-değer çifti ekler
print(sözlük)                   # Çıktı: {'ad': 'Ahmet', 'yaş': 30, 'şehir': 'İstanbul', 'meslek': 'Mühendis'}
del sözlük["şehir"]             # 'şehir' anahtarını siler
print(sözlük)                   # Çıktı: {'ad': 'Ahmet', 'yaş': 30, 'meslek': 'Mühendis'}
print(len(sözlük))              # Çıktı: 3
print("ad" in sözlük)           # Çıktı: True
print(sözlük.keys())            # Çıktı: dict_keys(['ad', 'yaş', 'meslek'])
print(sözlük.values())          # Çıktı: dict_values(['Ahmet', 30, 'Mühendis'])
print(sözlük.items())           # Çıktı: dict_items([('ad', 'Ahmet'), ('yaş', 30), ('meslek', 'Mühendis')])
sözlük.clear()                  # Sözlüğü temizler
print(sözlük)                   # Çıktı: {}  

#------------------------------------------------------------------

# Küme (Set) - Benzersiz Elemanlar
küme = {1, 2, 3, 4, 5}
küme2 = {4, 5, 6, 7, 8}
küme.add(6)                         # Küme'ye 6 ekler
print(küme)                         # Çıktı: {1, 2,
print(küme.remove(3))               # Küme'den 3'ü çıkarır
print(küme)                         # Çıktı: {1, 2, 4, 5, 6}
print(küme.union(küme2))            # Birleşim: {1, 2, 4, 5, 6, 7, 8}
print(küme.intersection(küme2))     # Kesişim: {4, 5}
print(küme.difference(küme2))       # Fark: {1, 2, 6}
print(küme.symmetric_difference(küme2))  # Simetrik Fark: {1, 2, 6, 7, 8}
print(len(küme))                    # Çıktı: 5
print(4 in küme)                    # Çıktı: True
küme.clear()                        # Küme'yi temizler
print(küme)                         # Çıktı: set() 

#------------------------------------------------------------------



