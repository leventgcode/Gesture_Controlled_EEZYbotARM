# Arduino Tabanlı Hareket Takibi Özellikli Robotik Kol

Bu proje, bir kamera aracılığıyla el hareketlerini gerçek zamanlı olarak takip edip bu hareketleri bir robotik kola aktaran, Arduino tabanlı bir kontrol sistemidir. El takibi için Google'ın **MediaPipe** kütüphanesi, görüntü işleme için **Python** ve motor kontrolü için **Arduino (C++)** kullanılmıştır.

Proje, İstanbul Aydın Üniversitesi Anadolu Bil Meslek Yüksekokulu Bilgisayar Programcılığı bölümü Ön Lisans / Dönem Projesi kapsamında geliştirilmiştir.

**Hazırlayanlar:** Bahadır Can Yüksel, Levent Ganiyusufoğlu, Gökdeniz Varol
**Danışman:** Dr. Öğr. Üyesi Hakan Burak Emekli

---

### [MediaPipe Hand Tracking](https://google.github.io/mediapipe/solutions/hands)

### [EEZYbotARM](https://www.thingiverse.com/thing:1015238)

Robot kol tasarımında EEZYbotARM modeli temel alınmış, parçalar 3D yazıcı ile üretilerek projeye özel hale getirilmiştir.

---

## Nasıl Çalışır?

1. Kameradan (webcam veya DroidCam ile telefon kamerası) alınan görüntü Python'da OpenCV ile işlenir.
2. MediaPipe, eldeki 21 eklem noktasını tespit eder.
3. Elin konumu (x, y, z) ve parmak açıklığı, 0–180° arası servo açılarına dönüştürülür.
4. Hesaplanan açılar seri port (HC-05 Bluetooth Module / USB) üzerinden Arduino Uno'ya gönderilir.
5. Arduino, gelen veriyi ayrıştırıp 4 adet SG90 servo motoru sürerek robot kolu hareket ettirir.

```
Kamera → Python (OpenCV + MediaPipe) → Seri Haberleşme → Arduino (C++) → Servo Motorlar
```

---

## Kullanılan Donanımlar

| Bileşen | Görev |
|---|---|
| Arduino UNO R3 | Ana mikrodenetleyici |
| Arduino UNO R3 Proto Shield Kit | Devre düzeni ve bağlantı |
| HC-05 Bluetooth Module | Kablosuz seri veri iletimi |
| SG90 Servo Motor (x4) | Eklem hareketleri ve kavrama |
| 1000 µF 25V Kondansatör | Gerilim dalgalanmalarını dengeleme |
| 4'lü AA Pil Yuvası | Servo motorlar için harici 6V güç |
| Jumper Kablo (E-E) | Bileşenler arası bağlantı |
| DroidCam | Telefon kamerasını PC kamerası olarak kullanma |

## Kullanılan Yazılımlar

- **Python** — Görüntü işleme ve hareket takibi (OpenCV, MediaPipe, PySerial)
- **C++** — Arduino IDE üzerinden mikrodenetleyici programlama (Servo.h)

---

## Kurulum ve Kullanım

### 1. Devre Bağlantısı

Servo motorların sinyal hatlarını Arduino'nun PWM destekli dijital pinlerine bağlayın:

```
s1 (Z - sağ/sol)   → Pin 3
s2 (Y - yukarı/aşağı) → Pin 5
s3 (X - ileri/geri)   → Pin 6
s4 (Grip - tutucu)    → Pin 9
```

HC-05 Bluetooth modülünü proto shield üzerindeki breadboard'a yerleştirin ve tüm bileşenler için ortak toprak (GND) bağlantısı yapın.

### 2. Arduino Kodunu Yükleme

`sketch_apr22a.ino` dosyasını Arduino IDE ile açıp karta yükleyin. Kod, seri porttan gelen `z,y,x,grip` formatındaki veriyi ayrıştırarak servo motorlara iletir.

```cpp
Serial.begin(9600);
```

> **Not:** Kod yüklerken HC-05 modülünün TX/RX pinlerini geçici olarak çıkarmanız, yükleme hatalarını önler.

### 3. Python Ortamını Hazırlama

Gerekli kütüphaneleri kurun:

```bash
pip install opencv-python mediapipe pyserial
```

### 4. Kamera Kaynağını Ayarlama

`robot_kol_guncel.py` içinde kamerayı seçin:

```python
cap = cv2.VideoCapture(0)  # dahili/harici webcam
```

DroidCam kullanılacaksa telefon ile bilgisayarın aynı ağda olduğundan emin olun ve DroidCam istemcisinden gelen IP/port bilgisini kullanın.

### 5. Bağlantı Noktasını (COM Port) Ayarlama

Kendi sisteminizdeki Arduino'nun bağlı olduğu portu girin:

```python
arduino = serial.Serial('COM7', 9600)
```

### 6. Çalıştırma

```bash
python robot_kol_guncel.py
```

Program çalışırken kamera penceresinde el iskeleti çizilir. **ESC** tuşuna basıldığında kamera ve seri bağlantı güvenli şekilde kapatılır.

---

## Koordinat – Motor Açısı Dönüşümü

| Eksen | Kaynak Veri | Kontrol Ettiği Hareket |
|---|---|---|
| Z | El merkezinin yatay konumu (x) | Taban dönüşü (sağ/sol) |
| Y | El merkezinin dikey konumu (y) | Kolun yukarı/aşağı hareketi |
| X | MediaPipe derinlik verisi (z) | Kolun ileri/geri uzanması |
| Grip | İşaret parmağının açık/kapalı durumu | Tutucunun açılıp kapanması |

Kavrama mantığı: işaret parmağı ucu (landmark 8), ikinci eklemin (landmark 6) üzerindeyse parmak "açık" kabul edilir ve tutucu açılır; aksi halde tutucu kapanır.

---

## Proje Dosyaları

```
├── robot_kol_guncel.py   # Python - hareket takibi ve seri iletişim
├── sketch_apr22a.ino     # Arduino - servo motor kontrolü
└── README.md
```

---

## Geliştirilebilir Noktalar

- İki elin aynı anda takip edilerek çift kollu kontrol sağlanması
- Yumuşak geçiş (smoothing) algoritması ile ani servo sıçramalarının azaltılması
- Bluetooth yerine Wi-Fi/ESP32 tabanlı kablosuz kontrol
- Ters kinematik (inverse kinematics) ile daha doğal kol hareketleri

---

## Kaynakça / Referanslar

- [MediaPipe Hands](https://google.github.io/mediapipe/solutions/hands)
- [EEZYbotARM](https://www.thingiverse.com/thing:1015238)
- [DroidCam](https://www.dev47apps.com/)
