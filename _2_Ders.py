import cv2 #OpenCV kütüphanesi
import numpy as np #Matematiksel matris kütüphanesiymiş.bundan sonra her yerde np olarak kullanabilirsin.

def resim_alma():
    YOL = "images.jpg" #resim dosyasının yolu eğer bunun yerine dosyanın resmin adını yazarsan resim ve onun değerleri gelir.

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
def kamera_alma():
    print("Kamera Fonksiyonu Çalışmaya Başladı..")
    kamera = cv2.VideoCapture(0)
    if not kamera.isOpened():
        print("Kamera Çalışmadı")
        return 
    while True:
        ok, kare = kamera.read()
        if not ok:
            break
        kare = cv2.resize(kare, (400,300))
        kare = cv2.flip(kare, 1) #0 verirsen aynalıyormuş 
        cv2.imshow("Kamera Çalışıyor", kare)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    kamera.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    print("Görüntü İşleme Workshop --> Resim Video Kamera Uygulaması")
    resim_alma()
    kamera_alma()
