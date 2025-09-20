import numpy as np

print("----------------------------------------------------\n")

num1 = np.random.randint(10,100,6)   # 10-100 arasında rastgele 6 tam sayı üretir
num2 = np.random.randint(10,100,6)   # 10-100 arasında rastgele 6 tam sayı üretir

print(num1)
print(num2)

result = num1 + num2     # array toplama (eleman eleman toplama)
result1 = num1 + 10      # tüm değerlere 10 ekleme
result2 = num1 - num2    # array çıkarma (eleman eleman çıkarma)
result3 = num1 - 10      # tüm değerlerden 10 çıkarma
result4 = num1 * num2    # array çarpma (eleman eleman çarpma)
result5 = num1 * 10      # tüm değerleri 10 ile çarpma
result6 = num1 / 10      # tüm değerleri 10'a bölme
result7 = np.sin(num1)   # her elemanın sinüsünü alma (radyan cinsinden)
result8 = np.cos(num1)   # her elemanın kosinüsünü alma
result9 = np.sqrt(num1)  # her elemanın karekökünü alma
result10 = np.log(num1)  # her elemanın doğal logaritmasını (ln) alma

print(result)
print(result1)
print(result2)
print(result3)
print(result4)
print(result5)
print(result6)
print(result7)
print(result8)
print(result9)
print(result10)

print("----------------------------------------------------\n")

mnum1 = num1.reshape(2,3)   # num1 dizisini 2x3 matris haline getirme
mnum2 = num2.reshape(2,3)   # num2 dizisini 2x3 matris haline getirme

print(mnum1)
print(mnum2)

result11 = np.vstack((mnum1,mnum2))  # dikey (alt alta) birleştirme
result12 = np.hstack((mnum1,mnum2))  # yatay (yan yana) birleştirme
print(result11)
print(result12)

print("----------------------------------------------------\n")

result13 = num1 >= 50       # elemanların 50'den büyük veya eşit olma durumu (True/False)
result14 = num1 % 2 == 0    # elemanların çift olma durumu (True/False)
print(result13)
print(result14)

print(num1[result13])       # 50 ve üzerindeki elemanları yazdırma
print(num1[result14])       # sadece çift elemanları yazdırma
