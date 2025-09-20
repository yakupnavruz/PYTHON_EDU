# Sorular
soru1 = input("Soru 1: Python bir programlama dilidir. (Evet/Hayır): ")
soru2 = input("Soru 2: Dünya düz mü? (Evet/Hayır): ")
soru3 = input("Soru 3: Su 100 derecede kaynar mı? (Evet/Hayır): ")

# Kullanıcı cevapları
kullanıcı_cevaplar = {"soru1": soru1, "soru2": soru2, "soru3": soru3}

# Doğru cevaplar
dogru_cevaplar = {"soru1": "Evet", "soru2": "Hayır", "soru3": "Evet"}

doğru_sayısı = 0
yanlış_sayısı = 0

# Kontrol
for soru, cevap in kullanıcı_cevaplar.items():
    if cevap.capitalize() == dogru_cevaplar[soru]:
        doğru_sayısı += 1
    else:
        yanlış_sayısı += 1

print(f"Doğru sayısı: {doğru_sayısı}, Yanlış sayısı: {yanlış_sayısı}")
