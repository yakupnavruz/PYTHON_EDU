print("Kütüphane Uygulamasına Hoşgeldiniz!")

def kitap_ekleme():
    print("\nLütfen kitap bilgilerini giriniz.")
    ad = input("Kitap adı: ")
    yazar = input("Yazar adı: ")
    sayfa = int(input("Sayfa sayısı: "))
    yil = int(input("Yayın yılı: "))
    kitap = {"ad": ad, "yazar": yazar, "sayfa": sayfa, "yil": yil}
    return kitap


def kitap_listeleme(kutuphane):
    if not kutuphane:
        print("Kütüphanede kitap yok.")
        return
    print("\nKütüphanedeki Kitaplar:")
    for idx, kitap in enumerate(kutuphane, start=1):
        print(f"{idx}. {kitap['ad']} - {kitap['yazar']} - {kitap['sayfa']} sayfa - {kitap['yil']}")


def kitap_aralama(kutuphane):
    if not kutuphane:
        print("Kütüphanede kitap yok.")
        return
    aranan = input("Aramak istediğiniz kitabın adını giriniz: ")
    for kitap in kutuphane:
        if kitap['ad'].strip().lower() == aranan.strip().lower():
            print(f"Kitap bulundu: {kitap['ad']} - {kitap['yazar']} - {kitap['sayfa']} sayfa - {kitap['yil']}")
            return
    print("Kitap bulunamadı.")


def main():
    kutuphane = []

    while True:
        print("""
Kütüphane Uygulaması Menüsü:
1 - Kitap Ekle
2 - Kitap Listele
3 - Kitap Ara
4 - Çıkış
""")
        secim = input("Seçiminiz (1/2/3/4): ").strip()
        if secim == '1':
            kitap = kitap_ekleme()
            kutuphane.append(kitap)
        elif secim == '2':
            kitap_listeleme(kutuphane)
        elif secim == '3':
            kitap_aralama(kutuphane)
        elif secim == '4':
            print("Programdan çıkılıyor...")
            break
        else:
            print("Geçersiz seçim, tekrar deneyin.")

if __name__ == "__main__":
    main()
