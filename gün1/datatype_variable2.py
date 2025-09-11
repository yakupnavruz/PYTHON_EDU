# Kullanıcıdan ürün bilgilerini alıp sepet.txt dosyasına kaydeden ve toplam fiyatı hesaplayan program


def urun_bilgileri_al():
    urun_adı = input("Ürün Adı: ")
    urun_fiyat = float(input("Ürün Fiyatı (TL): "))
    urun_adet = int(input("Ürün Adedi: "))
    
    return urun_adı, urun_adet, urun_fiyat


def sepet(urun_adı, urun_adet, urun_fiyat):
    with open("/Users/yakupnavruz/python/gün1.2/sepet.txt", "a", encoding="utf-8") as file:
        file.write(
            f"Ürün Adı: {urun_adı}\n"
            f"Ürün Adedi: {urun_adet}\n"
            f"Ürün Fiyatı: {urun_fiyat} TL\n"
            "-------------------------\n"
        )


def toplam_fiyat_hesapla():
    toplam = 0.0
    cur_fiyat = None
    cur_adet = None

    try:
        with open("sepet.txt", "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if line.startswith("Ürün Fiyatı:"):
                    # 'Ürün Fiyatı: 12.5 TL' -> 12.5
                    cur_fiyat = float(line.split(":")[1].strip().split()[0])
                elif line.startswith("Ürün Adedi:"):
                    cur_adet = int(line.split(":")[1].strip())
                elif line.startswith("-"):
                    # ürün bloğu bitti
                    if cur_fiyat is not None and cur_adet is not None:
                        toplam += cur_fiyat * cur_adet
                    cur_fiyat = None
                    cur_adet = None
            # dosya sonu, son blok için
            if cur_fiyat is not None and cur_adet is not None:
                toplam += cur_fiyat * cur_adet
    except FileNotFoundError:
        pass

    return toplam


def main():
    # Yeni sepet: önce dosyayı temizle
    open("/Users/yakupnavruz/python/gün1.2/sepet.txt", "w", encoding="utf-8").close()

    while True:
        print("\nÜrün Ekleme")
        urun_adı, urun_adet, urun_fiyat = urun_bilgileri_al()
        sepet(urun_adı, urun_adet, urun_fiyat)
        devam = input("Başka bir ürün eklemek ister misiniz? (Evet/Hayır): ")
        if devam.strip().lower() != "evet":
            break

    print("Sepetiniz güncellendi. Teşekkürler!")
    toplam_fiyat = toplam_fiyat_hesapla()
    print(f"Toplam Fiyat: {toplam_fiyat:.2f} TL")


if __name__ == "__main__":
    main()