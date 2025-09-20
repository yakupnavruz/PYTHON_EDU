
# Matris Nedir? 
# Matris, sayıları dikdörtgen bir düzende tutan iki boyutlu bir veri yapısıdır.
# Satırlar ve sütunlar halinde düzenlenmiş sayılardan oluşur.
# Matrisler, matematikte ve bilgisayar bilimlerinde yaygın olarak kullanılır.   



# 3x3 matris (3 satır, 3 sütun)
matris = [
    [1, 2, 3],   # 0. satır
    [4, 5, 6],   # 1. satır
    [7, 8, 9]    # 2. satır
]

print("Tüm matris:")
for satir in matris:
    print(satir)

print("\nTek tek elemanlara erişim:")
print("matris[0][0] =", matris[0][0])  # 1. satır 1. sütun → 1
print("matris[1][2] =", matris[1][2])  # 2. satır 3. sütun → 6
print("matris[2][1] =", matris[2][1])  # 3. satır 2. sütun → 8

print("\nTüm elemanları gezelim:")
for i in range(len(matris)):          # satırlar
    for j in range(len(matris[i])):   # sütunlar
        print(f"matris[{i}][{j}] = {matris[i][j]}")



#Nerelerde kullanılır?
# Bilgisayar Grafikleri: Görüntü işleme ve grafiklerde pikselleri temsil etmek için kullanılır.
# Veri Bilimi ve Makine Öğrenimi: Veri setlerini ve özellikleri temsil etmek
# Fizik ve Mühendislik: Fiziksel sistemlerin modellenmesi ve simülasyonunda kullanılır.
# Oyun Geliştirme: Oyun dünyasındaki nesnelerin konumlarını ve hareketlerini temsil etmek için kullanılır.
# Matematiksel Hesaplamalar: Lineer cebir işlemlerinde yaygın olarak kullanılır.
# Ekonomi ve Finans: Finansal modellerde ve ekonomik analizlerde kullanılır.
# Robotik: Robotların çevrelerini algılaması ve hareket etmesi için kullanılır.
# Bilgisayar Görüntüsü: Görüntü işleme ve analizinde kullanılır.
# Coğrafi Bilgi Sistemleri (GIS): Harita verilerini ve coğrafi bilgileri temsil etmek için kullanılır.
# Yapay Zeka: Sinir ağları ve diğer yapay zeka modellerinde kullanılır.
# Simülasyonlar: Fiziksel ve sosyal sistemlerin simülasyonunda kullanılır.
# İstatistik: Veri analizi ve istatistiksel hesaplamalarda kullanılır.
# Kriptografi: Şifreleme algoritmalarında kullanılır.
# Bilgisayar Ağları: Ağ topolojilerini ve veri akışını modellemek için kullanılır.
# Biyoinformatik: Genetik verilerin ve biyolojik dizilimlerin analizinde kullanılır.
# Meteoroloji: Hava durumu modelleri ve tahminlerinde kullanılır.
# Sağlık Bilimleri: Tıbbi görüntüleme ve biyomedikal verilerin analizinde kullanılır.
# Eğitim: Matematik ve bilgisayar bilimi eğitiminde temel bir kavram olarak öğretilir.
# Veri Tabanları: İlişkisel veri tabanlarında veri organizasyonu için kullanılır.
# Endüstri ve Üretim: Üretim süreçlerinin optimizasyonunda kullanılır.
# Telekomünikasyon: Sinyal işleme ve veri iletiminde kullanılır.
# Yapay Zeka ve Makine Öğrenimi: Özellik matrisleri ve veri setlerinin temsilinde kullanılır.
# Fiziksel Simülasyonlar: Fiziksel olayların modellenmesi ve simülasyonunda kullanılır.
# Bilgisayar Bilimleri: Algoritma geliştirme ve veri yapılarında kullanılır.
# Grafik Tasarım: Grafik ve animasyon oluşturma süreçlerinde kullanılır.
# Veri Görselleştirme: Büyük veri setlerinin görselleştirilmesinde kullanılır.
# Oyun Teorisi: Stratejik etkileşimlerin modellenmesinde kullanılır.
# Yapay Sinir Ağları: Sinir ağlarının katmanlarını ve bağlantılarını temsil etmek için kullanılır.  

