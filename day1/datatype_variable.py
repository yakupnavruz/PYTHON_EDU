#Kullanıcıdan bazı bilgileri al,
#Doğru veri tiplerinde sakla,
#Ekrana düzenli şekilde yazdır.

ad = input("Adınız: ")
soyad = input("Soyadınız: ")
yas = int(input("Yaşınız: "))
boy = float(input("Boyunuz (metre cinsinden): "))
kilo = float(input("Kilonuz (kg cinsinden): "))
öğrenci_mi = input("Öğrenci misiniz? (Evet/Hayır): ")
öğrenci_mi = True if öğrenci_mi.lower() == "evet" else False


yakup
with open("kullanici_bilgileri.txt", "w", encoding="utf-8") as file:
    file.write(
        f"Ad: {ad}\n"
        f"Soyad: {soyad}\n"
        f"Yaş: {yas}\n"
        f"Boy: {boy}\n"
        f"Kilo: {kilo}\n"
        f"Öğrenci mi: {öğrenci_mi}\n"
    )


with open("kullanici_bilgileri.txt", "r", encoding="utf-8") as file:
    print("\nKullanıcı Bilgileri:")
    print(file.read())



bmi = kilo / (boy ** 2)
print(f"Vücut Kitle İndeksiniz (BMI): {bmi:.2f}")

    