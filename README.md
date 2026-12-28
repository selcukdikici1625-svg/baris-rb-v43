# Barış RB V43

Radyoaktif serpinti alarm devresi ve arazi haritası. Tasarımcı: **Selçuk Dikici**, Endüstri Mühendisi.

Robot silahsızdır. Şüpheli mayın, kimyasal veya biyolojik noktayı yalnızca işaretler; dokunmaz, teşhis koymaz.

![Barış RB V43](robot_3b/gorunum.png)

> **Prototip taslağıdır, üretime hazır değildir.** Hiçbir parçası üretilip denenmedi. İşaretsiz alan güvenli demek değildir; robot mayınları kaçırabilir ve yaklaşık 156 kg ağırlığıyla mayını patlatabilir.

## Lisans

Endüstriyel ve ticari kullanımı **yasaktır**. Türkiye Cumhuriyeti kamu kurumları **ücretsiz** kullanabilir. Diğer kullanımlar yazılı izne bağlıdır. Ayrıntı: [LICENSE](LICENSE).

## Robot nasıl çalışır?

Görseller 3B tasarım modelinden alındı. Robot henüz üretilmedi.

### 1. Taşı

<img src="web/gorseller/adim-tasi.jpg" width="420" alt="Taşı">

Kanatlar ve sensör kolu katlanır. Yaklaşık 156 kg olan robot araca rampayla çıkar.

### 2. Şarj ol

<img src="web/gorseller/adim-sarj.jpg" width="420" alt="Şarj ol">

Kanatlar açılır, orta panel güneşe eğilir ve batarya dolar.

### 3. Tara

<img src="web/gorseller/adim-tara.jpg" width="420" alt="Tara">

Kol iner. Gama, metal ve gaz sensörleri paletlerin önündeki zemini ölçer.

### 4. İşaretle

<img src="web/gorseller/adim-isaretle.jpg" width="420" alt="İşaretle">

Şüphe varsa robot durur, kendi izinden geri çekilir ve boya bırakır.

### 5. Yayımla

<img src="web/gorseller/adim-yayimla.jpg" width="420" alt="Yayımla">

Ölçümler GPS konumuyla sunucuya gider, harita ve arazi listesi güncellenir.

## Robotu tanıyın

Resimlerdeki sarı numaralar altlarındaki tabloya karşılık gelir.

### Önden görünüş

Güneş panelleri açık, sensör başlığı zemine inik.

![Önden görünüş](web/gorseller/robot-on.jpg)

| No | Parça | Görevi |
|---|---|---|
| 1 | GPS alıcıları | İki alıcı, konumu ve robotun yönünü verir. |
| 2 | Tepe lambası | Robotun çalıştığını ve uyarıyı uzaktan gösterir. |
| 3 | Kamera | Yolu ve olağandışı cisimleri gösterir. |
| 4 | Güneş panelleri | Bir orta panel ve iki katlanır kanat, toplam yaklaşık 190 W. |
| 5 | Ön acil durdurma | Robotu elle durdurmak içindir. |
| 6 | Gama sensörü | Doz hızını zemine yakın ölçer. |
| 7 | Gaz sensörü | Kimyasal kalıntı şüphesi için havayı yoklar, parçacıkları sayar. |
| 8 | Metal algılama bobinleri | 860 mm genişlikte, paletlerden geniş. Mayın şüphesi için metal arar. |
| 9 | Çamurluk | Paleti örter. Üzerine basmayın. |
| 10 | Radyo anteni | Veriyi ve komutları taşır. |

### İçinde ne var?

Robot boydan kesilmiş hâlde.

![İçinde ne var?](web/gorseller/robot-kesit.jpg)

| No | Parça | Görevi |
|---|---|---|
| 1 | Batarya | 24 V LiFePO4, yaklaşık 1,3 kWh. Robotun enerji deposu. |
| 2 | Tahrik motoru | Her palet için bir motor vardır. |
| 3 | Kaldırma pistonu | Paneli güneşe doğru 0-35° eğer. |
| 4 | Orta panel | Tarama sürerken de elektrik üretir. |
| 5 | Gama sensörü | Bobinleri etkilememesi için kolun üzerindedir. |
| 6 | Sensör başlığı | Bobinler vidalı, contalı kapağın altındadır. |
| 7 | Taşıyıcı tekerlekler | Ağırlığı palet boyunca yayar. |

### Arkadan görünüş

İşaretleme ve durdurma donanımı.

![Arkadan görünüş](web/gorseller/robot-arka.jpg)

| No | Parça | Görevi |
|---|---|---|
| 1 | Arka acil durdurma | Robotun arkasından erişilir. |
| 2 | İşaret boyası | Basınçsız, su bazlı boya haznesi. Şüpheli noktanın gerisine iz bırakır. |
| 3 | Hava istasyonu | Rüzgâr, yağmur ve sıcaklığı ölçer. |
| 4 | Tahliye vanası | Batarya gaz çıkarırsa gövdedeki basıncı boşaltmak içindir. |

## Robot parçaları

Kütleler bir adet içindir ve tahminîdir. Görseller aynı ölçekte değildir. Vida, rulman ve pim gibi küçük parçalar burada yer almaz.

### Gövde ve şasi

| Görsel | Parça | Adet | Malzeme | Kütle | Görevi | 3B dosya |
|---|---|---|---|---|---|---|
| <img src="web/gorseller/parca/hull.jpg" width="140" alt="Gövde"> | Gövde | 1 | Alüminyum 5083, lazer kesim ve kaynak | 14,8 kg | Bataryayı ve elektroniği taşır. | [STEP](robot_3b/parcalar/hull.step) |
| <img src="web/gorseller/parca/cover.jpg" width="140" alt="Üst kapak"> | Üst kapak | 1 | Alüminyum 5083, lazer kesim ve kaynak | 6,2 kg | Gövdeyi kapatır, direği ve paneli taşır. | [STEP](robot_3b/parcalar/cover.step) |
| <img src="web/gorseller/parca/side_frame.jpg" width="140" alt="Palet şasisi"> | Palet şasisi | 2 | Alüminyum 6061, kaynaklı | 8,3 kg | Tekerlekleri ve motoru gövdeye bağlar. | Tam modelde |
| <img src="web/gorseller/parca/guard_right.jpg" width="140" alt="Palet iç koruması"> | Palet iç koruması | 2 | Alüminyum 5052, lazer kesim | 3,1 kg | Hareketli paleti yandan örter. | [STEP](robot_3b/parcalar/guard_right.step) |
| <img src="web/gorseller/parca/fender.jpg" width="140" alt="Çamurluk"> | Çamurluk | 2 | Alüminyum 5052, bükümlü | 2,9 kg | Paletin üstünü örter. Üzerine basmayın. | Tam modelde |

### Yürüyüş takımı

| Görsel | Parça | Adet | Malzeme | Kütle | Görevi | 3B dosya |
|---|---|---|---|---|---|---|
| <img src="web/gorseller/parca/track.jpg" width="140" alt="Kauçuk palet"> | Kauçuk palet | 2 | Hazır parça, 150 mm genişlik | 8,5 kg | Yumuşak ve engebeli zeminde ilerletir. | Satın alınır |
| <img src="web/gorseller/parca/motor.jpg" width="140" alt="Tahrik motoru"> | Tahrik motoru | 2 | Hazır parça, 24 V, 150 W, 60 Nm | 5 kg | Her paleti ayrı sürer. | Satın alınır |
| <img src="web/gorseller/parca/sprocket.jpg" width="140" alt="Cer dişlisi"> | Cer dişlisi | 2 | Alüminyum 6061, kaynaklı | 1,8 kg | Motorun gücünü palete aktarır. | Tam modelde |
| <img src="web/gorseller/parca/idler_wheel.jpg" width="140" alt="Gergi tekeri"> | Gergi tekeri | 4 | PA6 plastik, talaşlı | 1,1 kg | Paleti önde gergin tutar. | [STEP](robot_3b/parcalar/idler_wheel.step) |
| <img src="web/gorseller/parca/wheel.jpg" width="140" alt="Yol makarası"> | Yol makarası | 20 | PA6 plastik, talaşlı | 0,47 kg | Robotun ağırlığını palete yayar. | [STEP](robot_3b/parcalar/wheel.step) |

### Enerji

| Görsel | Parça | Adet | Malzeme | Kütle | Görevi | 3B dosya |
|---|---|---|---|---|---|---|
| <img src="web/gorseller/parca/center_panel.jpg" width="140" alt="Orta güneş paneli"> | Orta güneş paneli | 1 | Hazır parça, 95 W, özel ölçü | 4,6 kg | Hareket hâlinde de elektrik üretir. | Satın alınır |
| <img src="web/gorseller/parca/wing.jpg" width="140" alt="Kanat paneli"> | Kanat paneli | 2 | Hazır parça, 47 W, özel ölçü | 2,6 kg | Dururken açılır, şarjı artırır. | Satın alınır |
| <img src="web/gorseller/parca/battery.jpg" width="140" alt="Batarya"> | Batarya | 1 | Hazır parça, LiFePO4 25,6 V 50 Ah | 12 kg | Üretilen elektriği depolar. | Satın alınır |
| <img src="web/gorseller/parca/deck_frame.jpg" width="140" alt="Panel çerçevesi"> | Panel çerçevesi | 1 | Alüminyum 6061, kaynaklı | 2,2 kg | Panelleri taşır ve birlikte eğer. | [STEP](robot_3b/parcalar/deck_frame.step) |
| <img src="web/gorseller/parca/actuator_body.jpg" width="140" alt="Kaldırma pistonu"> | Kaldırma pistonu | 1 | Hazır parça, 24 V, 1500 N | 1,6 kg | Paneli güneşe doğru eğer. | Satın alınır |

### Algılama ve işaretleme

| Görsel | Parça | Adet | Malzeme | Kütle | Görevi | 3B dosya |
|---|---|---|---|---|---|---|
| <img src="web/gorseller/parca/gamma.jpg" width="140" alt="Gama sensörü"> | Gama sensörü | 1 | Hazır parça, NaI(Tl) ve GM tüp | 1,4 kg | Radyasyon doz hızını ölçer. | Satın alınır |
| <img src="web/gorseller/parca/coils.jpg" width="140" alt="Metal dedektör bobini"> | Metal dedektör bobini | 3 | Hazır parça, 220 mm | 0,5 kg | Mayın şüphesi için metal arar. | Satın alınır |
| <img src="web/gorseller/parca/sensor_head.jpg" width="140" alt="Sensör başlığı"> | Sensör başlığı | 1 | HDPE plastik, talaşlı | 3,2 kg | Bobinleri korur. Metal olmadığı için ölçümü bozmaz. | [STEP](robot_3b/parcalar/sensor_head.step) |
| <img src="web/gorseller/parca/gas_sensor.jpg" width="140" alt="Gaz ve parçacık sensörü"> | Gaz ve parçacık sensörü | 1 | Hazır parça, PID ve elektrokimyasal | 0,7 kg | Kimyasal ve biyolojik şüpheyi yoklar. | Satın alınır |
| <img src="web/gorseller/parca/boom.jpg" width="140" alt="Sensör kolu"> | Sensör kolu | 1 | Cam elyaf (GFRP) | 2,5 kg | Sensörleri paletlerin önünde taşır. | [STEP](robot_3b/parcalar/boom.step) |
| <img src="web/gorseller/parca/paint_can.jpg" width="140" alt="İşaret boyası haznesi"> | İşaret boyası haznesi | 1 | Hazır parça, 500 ml, su bazlı | 0,8 kg | Şüpheli noktanın gerisini boyar. | Satın alınır |

### Konum, haberleşme ve güvenlik

| Görsel | Parça | Adet | Malzeme | Kütle | Görevi | 3B dosya |
|---|---|---|---|---|---|---|
| <img src="web/gorseller/parca/mast.jpg" width="140" alt="Sensör direği"> | Sensör direği | 1 | Alüminyum 6061, kaynaklı | 2,7 kg | GPS, kamera ve lambayı yüksekte tutar. | [STEP](robot_3b/parcalar/mast.step) |
| <img src="web/gorseller/parca/gnss.jpg" width="140" alt="GPS alıcısı"> | GPS alıcısı | 2 | Hazır parça, RTK, L1/L2 | 0,35 kg | Konumu ve yönü verir. | Satın alınır |
| <img src="web/gorseller/parca/camera.jpg" width="140" alt="Stereo kamera"> | Stereo kamera | 1 | Hazır parça, IP66 | 0,5 kg | Yolu ve derinliği görür. | Satın alınır |
| <img src="web/gorseller/parca/electronics.jpg" width="140" alt="Elektronik kutusu"> | Elektronik kutusu | 1 | Hazır kutu, IP67 | 3 kg | Bilgisayar, motor sürücü ve haberleşme içindedir. | Satın alınır |
| <img src="web/gorseller/parca/estop.jpg" width="140" alt="Acil durdurma düğmesi"> | Acil durdurma düğmesi | 2 | Hazır parça, IP67 | 0,3 kg | Biri önde, biri arkadadır. | Satın alınır |
| <img src="web/gorseller/parca/beacon.jpg" width="140" alt="Tepe lambası ve siren"> | Tepe lambası ve siren | 1 | Hazır parça, 95 dB | 0,4 kg | Çevredekileri ışık ve sesle uyarır. | Satın alınır |

## Harita ve arazi listesi

![Örnek harita](web/gorseller/harita.jpg)

Bu haritadaki veri **hayalîdir**, gerçek bir yeri göstermez. Her kare 50 metredir. Yeşil kareler ayrıntılı etüde değer ön adayları, sarıdan kırmızıya renkler artan dozu, mor kareler ve ünlemler mayın, kimyasal veya biyolojik şüpheyi gösterir. Yıl çubuğu Cs-137 azaldıkça sınıfların nasıl değiştiğini gösterir.

## Klasörler

- `robot_3b/`: robotun STEP modeli, `parcalar/` içinde üretilecek parçaların çoğu ayrı STEP dosyası olarak
- `web/`: saha merkezi sayfası, hayalî örnek veriyle

- `alarm_devresi/`: ESP32 yazılımı (Arduino IDE, Arduino-ESP32 3.x, TinyGPSPlus)
- `sunucu/`: harita sunucusu, yalnız Python 3.9+ ister
- `test/`: otomatik testler

## Sunucuyu çalıştırma

```
cd sunucu
python3 sunucu.py cihaz-ekle RBV43-01      # çıkan anahtarı saklayın
python3 sunucu.py calistir
python3 ornek_veri.py http://127.0.0.1:8043 RBV43-01 ANAHTAR   # hayalî deneme verisi
```

Tarayıcıda http://127.0.0.1:8043 açılır. Gerçek veriye geçmeden önce `baris.db` dosyasını silin ve cihazı yeniden ekleyin.

İnternete açarken programı doğrudan yayımlamayın. Önüne HTTPS veren bir ters vekil koyun, örneğin Caddy:

```
harita.ornek.org {
    reverse_proxy 127.0.0.1:8043
}
```

## Alarm devresi

![Alarm devresi şeması](web/gorseller/devre.png)

Geiger tüpünden geçen ışınım bir darbe üretir. Q1 bu darbeyi ESP32'nin okuyacağı düzeye çevirir. ESP32 darbeleri sayıp dozu hesaplar, ışıkları ve Q2 üzerinden sireni çalıştırır. Kırmızı çizgiler 400 V taşır.

1. `ayarlar.h` içine Wi-Fi bilgisini, sunucu adresini, anahtarı ve kök CA sertifikasını yazın.
2. `alarm_devresi.ino` dosyasını ESP32'ye yükleyin.
3. Kalibre bir cihazla karşılaştırıp `olcum.h` içindeki `USV_PER_CPM` değerini düzeltin.

| ESP32 | Bağlantı |
|---|---|
| 34 | Q1 kollektörü (Geiger darbesi), 10 kΩ ile 3,3 V'a |
| 25 / 26 / 27 | Yeşil / sarı / kırmızı LED, 330 Ω |
| 13 | Q2 üzerinden siren, 1 kΩ |
| 16 / 17 | GPS TX / RX |
| 32 | Susturma düğmesi, diğer ucu GND |
| 35 | Pil gerilimi, 100 kΩ + 100 kΩ bölücü |

400 V bölümü çarpar. Enerjiyi kesin, boşalmasını bekleyin ve yalıtımlı kapakla örtün.

## Robot bilgisayarından şüphe bildirme

`POST /api/olcum` gövdesine `"supheler": ["mayin"]` (`kimyasal`, `biyolojik`) eklenir. `X-Imza`, gövdenin cihaz anahtarıyla HMAC-SHA256 özetidir. `sira` cihaz başına artmalıdır. Alarm devresi ile robot bilgisayarı ayrı cihaz adı kullanmalıdır.

## Bilinen sınırlar

- ESP32 yazılımı kartta denenmedi ve derlenmedi. Ölçüm mantığı ile sunucu test edildi.
- Bağlantı yokken yapılan ölçümler saklanmaz; yerel alarm çalışır, harita eksik kalır.
- Gama ölçümü alfa yayan kirliliği göstermez.
- "Ön aday" yerleşim izni değildir. Karar yetkili kurumundur.

## Mühendislik kontrol tablosu

Tasarımcının üretimden önce tamamlayacağı kontroller. Değerler hesap veya bilgisayar testidir, gerçek parçada ölçülmedi.

| Konu | Modeldeki durum | Karar veya kontrol | Durum |
|---|---|---|---|
| Batarya | 25,6 V 50 Ah; ana sigorta, şalter ve kutup kapağı yok | Sigorta değeri, kablo kesiti, kutup yalıtımı | Açık |
| İtme kuvveti | Yaklaşık 1.240 N, insan algılama yok (hesap) | Tork sınırı, temas kenarı, kablosuz acil stop | Açık |
| Panel kapanması | Yaklaşık 630 N sıkıştırma (hesap) | Akım sınırı, bakım desteği | Açık |
| Menteşe ve piston pimleri | Kilitlenmiyor, titreşimle çıkabilir | Daha uzun, kopilyalı pimler | Açık |
| Ön kol | Motor mili kola kilitli değil, kol yaklaşık 8 kg | Kama veya çapraz cıvata | Açık |
| Kaldırma | Yaklaşık 156 kg, yük değeri belli halka yok | Kaldırma halkaları, vinç, hafifletme | Açık |
| Şasi | 6,5 kN dikey ve 1,6 kN yanal yükte güvenlik katsayısı 1,46, hedef 1,3 (bilgisayar testi) | Kaynak ve cıvata hesabı, yorulma | Kısmen denendi |
| Sensör direği | 550 N yanal yükte güvenlik katsayısı 1,74, hedef 1,3 (bilgisayar testi) | Rüzgâr ve titreşim | Kısmen denendi |
| Devrilme | Yanda yaklaşık 54°, önde ve arkada 45° (durağan hesap) | Hareket, rüzgâr ve eğim testi | Kısmen hesaplandı |
| Cıvatalı bağlantılar | Batarya kayışı, motor ve çamurluk cıvataları modelde var | Dayanım ve sıkma torku | Denenmedi |
| Panel ve kamera vidaları | Delikleri modelde yok | Delik yerleri ve vida ölçüsü | Açık |
| Sensörler ve alarm yazılımı | Kalibre edilmedi, ESP32'de derlenmedi | Kalibrasyon ve saha testi | Denenmedi |

## Robotun bilinen güvenlik eksikleri

Yapımdan önce giderilmeli ve yetkin bir mühendise kontrol ettirilmelidir:

- Batarya kutup kapakları, ana sigorta ve kilitlenebilir şalter yok; kısa devre ve yangın riski var.
- İnsanı algılayan veya temasla durduran donanım ve kablosuz acil stop yok.
- Güneş paneli kapanırken eli sıkıştırabilir; menteşe ve piston pimleri kilitlenmiyor.
- Yük değeri belli kaldırma halkaları yok. Robot elle kaldırılmamalıdır.
- Ön kolun motor mili kilitli değil, kol düşebilir.
- Çamurlukların üzerine basılmamalıdır.
