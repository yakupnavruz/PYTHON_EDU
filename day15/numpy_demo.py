import numpy as np

#1 Soru: [10, 15, 30, 45, 60] şeklinde bir NumPy dizisi oluştur.
num1 = np.array([10,15,30,45,60])
print(num1)

#2 Soru: 5’ten 15’e kadar (15 dahil değil) ardışık sayılardan oluşan bir NumPy dizisi oluştur.
num2 = np.arange(5,15)
print(num2)

#3 Soru: 50’den 100’e kadar 5’er artan sayılardan oluşan bir NumPy dizisi oluştur.
num3 = np.arange(50,100,5)
print(num3)

#4 Soru: 10 elemanlı, tüm elemanları 0 olan bir NumPy dizisi oluştur.
num4 = np.zeros(10)
print(num4)

#5 Soru: 0 ile 100 arasında eşit aralıklı 5 sayıdan oluşan bir NumPy dizisi oluştur.
num5 = np.linspace(0,100,5)
print(num5)

#6 Soru: 10 elemanlı, tüm elemanları 1 olan bir NumPy dizisi oluştur.
num6 = np.ones(10)
print(num6)

#7 Soru: 10 ile 30 arasında rastgele 5 tam sayıdan oluşan bir NumPy dizisi oluştur.
num7 = np.random.randint(10,30,5)
print(num7)

#8 Soru: 0 ile 1 arasında rastgele 10 sayıdan oluşan bir NumPy dizisi oluştur.
num8 = np.random.rand(10)
print(num8)

#9 Soru: 10 ile 50 arasında rastgele tam sayılardan oluşan 3x5 boyutunda bir matris oluştur.
num9 = np.random.randint(10,50,(3,5))
print(num9)

#10 Soru: 3x5 matrisin satır toplamlarını ve sütun toplamlarını ayrı ayrı hesapla.
num10 = num9.sum(axis=1)  # satır toplamları
numm10 = num9.sum(axis=0) # sütun toplamları
print(num10)
print(numm10)

#11 Soru: 3x5 matrisin minimum, maksimum ve ortalama değerini bul.
num11 = np.min(num9)
numm11 = np.max(num9)
nummm11 = np.mean(num9)
print(f"min :{num11}\nmax:{numm11}\nmean(ortalama):{nummm11}")

#12 Soru: 3x5 matrisin en büyük elemanının indeksini bul.
num12 = np.argmax(num9)
print(num12)

#13 Soru: 10’dan 20’ye kadar (20 hariç) sayılardan oluşan dizinin ilk 3 elemanını seç.
num13 = np.arange(10,20)
numm13 = num13[0:3]
print(numm13)

#14 Soru: 10’dan 20’ye kadar olan diziyi ters çevir.
num14 = num13[::-1]
print(num14)

#15 Soru: 3x5 matrisin 2. satırını seç.
num15 = num9[1]
print(num15)

#16 Soru: 3x5 matrisin 2. satır 3. sütunundaki elemanı seç.
num16 = num9[1,2]
print(num16)

#17 Soru: 3x5 matrisin 1. sütununu seç.
num17 = num9[:,0]
print(num17)

#18 Soru: 3x5 matrisin tüm elemanlarının karekökünü al.
num18 = np.sqrt(num9)
print(num18)

#19 Soru: -50 ile 50 arasında rastgele üretilmiş 10 sayı içinden pozitif ve çift olanları seç.
num19 = np.random.randint(-50,50,10)
numm19 = (num19 > 0) & (num19 %2 == 0)
print(num19[numm19])
