import numpy as np

#_______________________________________________________________________

# Dilimleme (Slicing)
# Bir NumPy dizisinin belirli bir bölümünü seçmek için dilimleme kullanılır.
# Dilimleme, başlangıç, bitiş ve adım değerlerini belirterek yapılır.
arr = np.arange(10)

print(arr[2:7])     # [2 3 4 5 6]
print(arr[:5])      # [0 1 2 3 4]
print(arr[5:])      # [5 6 7 8 9]
print(arr[::2])     # [0 2 4 6 8]
#_______________________________________________________________________


#Eleman erişimi 
# Belirli bir elemanı erişmek için indeksleme kullanılır.

arr = np.array([10, 20, 30, 40])

print(arr[0])   # 10
print(arr[-1])  # 40

mat = np.array([[1,2,3],[4,5,6]])
print(mat[0,1])  # 2
print(mat[1,:])  # [4 5 6]
print(mat[:,2])  # [3 6]

#_______________________________________________________________________



#dizi şekillendirme (reshaping)
# Bir dizinin şeklini değiştirmek için reshape() yöntemi kullanılır.
arr = np.arange(12)

print(arr.reshape(3,4))  # 3x4 matris
print(arr.reshape(2,2,3)) # 3 boyutlu dizi

# Tek boyuta indirme
mat = np.array([[1,2,3],[4,5,6]])
print(mat.flatten())  # [1 2 3 4 5 6]

#_______________________________________________________________________

#MATEMATİKSEL İŞLEMLER
# Temel matematiksel işlemler NumPy dizileri üzerinde doğrudan uygulanabilir.

arr = np.array([1,2,3,4])

print(arr + 10)     # [11 12 13 14]
print(arr * 2)      # [2 4 6 8]
print(arr ** 2)     # [1 4 9 16]

 
#_______________________________________________________________________


#Matematiksel fonksiyonlar

arr = np.array([1,4,9,16])

print(np.sqrt(arr))   # Karekök
print(np.log(arr))    # Doğal logaritma
print(np.sin(arr))    # Sinüs
print(np.exp(arr))    # e^x


#_______________________________________________________________________


#İstatistiksel işlemler
# NumPy, diziler üzerinde çeşitli istatistiksel işlemler yapmayı sağlar.

arr = np.array([10,20,30,40,50])

print(arr.mean())   # Ortalama
print(arr.min())    # Minimum
print(arr.max())    # Maksimum
print(arr.std())    # Standart sapma
print(arr.sum())    # Toplam

#_______________________________________________________________________

#istatiksel fonsiyonlar

arr = np.array([10,20,30,40,50])

print(arr.mean())   # Ortalama
print(arr.min())    # Minimum
print(arr.max())    # Maksimum
print(arr.std())    # Standart sapma
print(arr.sum())    # Toplam
print(np.median(arr)) # Medyan
print(np.var(arr))    # Varyans
print(np.percentile(arr, 25)) # 25. yüzdelik
print(np.percentile(arr, 75)) # 75. yüzdelik

#_______________________________________________________________________


#indexleme ve maskeleme
# Belirli koşullara göre elemanları seçmek için maskeleme kullanılır.

arr = np.array([10, 20, 30, 40, 50])

# Koşullu seçim
print(arr[arr > 25])   # [30 40 50]

# Boolean mask
mask = arr % 20 == 0
print(arr[mask])  # [20 40]


#_______________________________________________________________________


#matris işlemleri
# Matris çarpımı ve transpoz gibi işlemler için NumPy'nin matris fon

A = np.array([[1,2],[3,4]])
B = np.array([[5,6],[7,8]])

print(A + B)       # Matris toplama
print(A - B)       # Matris çıkarma
print(A * B)       # Eleman çarpımı
print(np.dot(A,B)) # Matris çarpımı
print(A.T)         # Transpoz

#_______________________________________________________________________


#rasgele sayılar
# NumPy, çeşitli dağılımlardan rasgele sayılar üretmeyi sağlar.

# 0-1 arası rastgele

print(np.random.rand(3))

# Normal dağılımdan
print(np.random.randn(3,3))

# Belirli aralıkta rastgele tam sayılar
print(np.random.randint(1, 10, 5))


#_______________________________________________________________________

# dizi birleştirme (concatenate, vstack, hstack)
a = np.array([1,2,3])
b = np.array([4,5,6])

# Tek boyutlu birleştirme
print(np.concatenate([a,b]))   # [1 2 3 4 5 6]

# 2 boyutlu birleştirme
arr1 = np.array([[1,2],[3,4]])
arr2 = np.array([[5,6]])

print(np.vstack([arr1,arr2]))   # Dikey birleştirme
print(np.hstack([arr1,arr2.T])) # Yatay birleştirme

#_______________________________________________________________________

# diziyi bölme (split)
arr = np.arange(10)

print(np.split(arr, 2))   # [array([0,1,2,3,4]), array([5,6,7,8,9])]
print(np.array_split(arr, 3))  # 3 parçaya bölme

#_______________________________________________________________________

# kopyalama işlemleri
a = np.array([1,2,3])

# Referans kopya
b = a
b[0] = 99
print(a)  # [99  2  3]  (a da değişti!)

# Gerçek kopya
c = a.copy()
c[1] = 100
print(a)  # [99  2  3]  (a değişmedi)
print(c)  # [ 99 100   3]

#_______________________________________________________________________

# lineer cebir işlemleri
A = np.array([[1,2],[3,4]])

print(np.linalg.inv(A))   # Matrisin tersi
print(np.linalg.det(A))   # Determinant
print(np.linalg.eig(A))   # Özdeğerler ve özvektörler

#_______________________________________________________________________

# rasgele sayıların tekrarlanabilirliği (seed)
np.random.seed(42)
print(np.random.randint(0,10,5))  # Her çalıştırmada aynı sonuç

#_______________________________________________________________________

# pratik örnekler
arr = np.arange(1,21).reshape(4,5)
print(arr)

# 10'dan büyük sayıları seç
print(arr[arr > 10])

# Satır ve sütun toplamları
print(arr.sum(axis=0))  # sütunların toplamı
print(arr.sum(axis=1))  # satırların toplamı

#_______________________________________________________________________

# maskeli atama
arr = np.array([1,2,3,4,5,6])
arr[arr % 2 == 0] = 0   # Çift sayıları 0 yap
print(arr)  # [1 0 3 0 5 0]

#_______________________________________________________________________

# çok boyutlu dizilerde işlemler
arr3d = np.arange(27).reshape(3,3,3)
print(arr3d)

# Belirli bir düzlem seçmek
print(arr3d[0])   # İlk 2D matris
print(arr3d[:,1,:]) # Tüm katmanların 2. satırı






