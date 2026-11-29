import cv2 #Opencv kütüphanesi
import numpy as np #Matematiksel matris kütüphanesiymiş.bundan sonra her yerde np olarak kullanabilirsin.
YOL = "resim" #resim dosyasının yolu eğer bunun yerine dosyanın resmin adını yazarsan resim ve onun değerleri gelir.

gorsel = cv2.imread(YOL) #resmi oku

if gorsel is None: #resim okunamadıysa yani boşsa
    print("Görsel Dosyası Boş Geldi, Lütfen Ayarlamayı Yapın")
    gorsel = np.zeros((300,400,3),dtype=np.uint8) # öneri bu:boş bir matris oluşturuyoruz.
    cv2.rectangle(gorsel, (50, 50), (350, 250), (0, 165, 255), -1) #matrisin içine bir dikdörtgen çiziyoruz. (0,165,255) rengi turuncu
    cv2.circle(gorsel, (200, 150), 60, (255,0,0)) #mavi üstteki turuncu
#Resmin Künyesini elde etme
yukseklik, genislik, kanal = gorsel.shape #görselin boyutlarını alıyoruz.

print("Gorselin Boyutları", gorsel.shape) #görselin boyutlarını yazdırıyoruz.
print("Gorselin Yüksekliği", yukseklik) #görselin yüksekliğini yazdırıyoruz.
print("Gorselin Genişliği", genislik) #görselin genişliğini yazdırıyoruz.
print("Gorselin Kanal", kanal) #görselin kanallarını yazdırıyoruz.

cv2.imshow("1. Gorsel", gorsel) #görseli ekranda gösteriyoruz.
cv2.waitKey(0) #Klavye tuşuna basılmasını bekliyoruz.
cv2.destroyAllWindows() #Pencereleri kapatıyoruz.
