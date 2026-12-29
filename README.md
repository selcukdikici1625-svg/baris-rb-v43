# Barış RB V43

Radyoaktif serpinti alarm devresi ve arazi haritası. Tasarımcı: **Selçuk Dikici**, Endüstri Mühendisi.

Robot silahsızdır. Şüpheli mayın, kimyasal veya biyolojik noktayı yalnızca işaretler; dokunmaz, teşhis koymaz.

![Barış RB V43](robot_3b/gorunum.png)

> **Prototip taslağıdır, üretime hazır değildir.** Hiçbir parçası üretilip denenmedi. İşaretsiz alan güvenli demek değildir; robot mayınları kaçırabilir ve yaklaşık 162,5 kg ağırlığıyla mayını patlatabilir.

## Videolar

Videolar 3B modelden üretilmiş sessiz canlandırmalardır. Robot henüz üretilmedi ve sahada denenmedi. Oynatmak için resme tıklayın.

### Robot nasıl çalışır?

[![Robot nasıl çalışır?](web/video/baris_rb_v43_nasil_calisir.gif)](web/video/baris_rb_v43_nasil_calisir.mp4)

36 saniye. Taşıma, şarj, tarama, işaretleme ve haritaya yayımlama. [MP4 dosyası](web/video/baris_rb_v43_nasil_calisir.mp4)

### 10 aşamada montaj

[![10 aşamada montaj](web/video/baris_rb_v43_montaj.gif)](web/video/baris_rb_v43_montaj.mp4)

42 saniye. Boş gövdeden tamamlanmış robota kadar. [MP4 dosyası](web/video/baris_rb_v43_montaj.mp4)

## Lisans

Endüstriyel ve ticari kullanımı **yasaktır**. Türkiye Cumhuriyeti kamu kurumları **ücretsiz** kullanabilir. Diğer kullanımlar yazılı izne bağlıdır. Ayrıntı: [LICENSE](LICENSE).

## Robot nasıl çalışır?

Görseller 3B tasarım modelinden alındı. Robot henüz üretilmedi.

### 1. Taşı

<img src="web/gorseller/adim-tasi.jpg" width="420" alt="Taşı">

Kanatlar ve sensör kolu katlanır. Yaklaşık 162,5 kg olan robot vinçle araca yüklenir.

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
| 8 | Metal algılama bobinleri | 860 mm genişlikteki başlığın içinde. Mayın şüphesi için metal arar. |
| 9 | Çamurluk | Paleti örter. “BASMAYIN” etiketi taşır. |
| 10 | Radyo anteni | Veriyi ve komutları taşır. |
| 11 | Kablosuz acil stop alıcısı | Uzaktan durdurma ve sinyal kesilince durma içindir. |
| 12 | Ön temas tamponu | Birine değince robotu durdurmak içindir. Metal içermez. |
| 13 | Kaldırma halkası | Dört adettir. Robot vinçle bu halkalardan kaldırılır. |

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
| 8 | Kutup kapağı | Batarya kutbunun metale değmesini önlemek içindir. |
| 9 | Bakım desteği | Panel altında çalışırken paneli açık tutmak içindir. |
| 10 | Ön tampon | Sensör başlığının önünü sarar. |
| 11 | Arka tampon | Geri giderken teması algılamak içindir. |

### Arkadan görünüş

İşaretleme ve durdurma donanımı.

![Arkadan görünüş](web/gorseller/robot-arka.jpg)

| No | Parça | Görevi |
|---|---|---|
| 1 | Arka acil durdurma | Robotun arkasından erişilir. |
| 2 | Ana şalter | Bataryayı ayırır, asma kilitle kilitlenebilir. |
| 3 | İşaret boyası | Basınçsız, su bazlı boya haznesi. Şüpheli noktanın gerisine iz bırakır. |
| 4 | Hava istasyonu | Rüzgâr, yağmur ve sıcaklığı ölçer. |
| 5 | Arka temas tamponu | Palet genişliğindedir, değince durdurmak içindir. |
| 6 | Kablosuz stop alıcısı | Üst kapağın arkasındadır. |

## Robot parçaları

Kütleler bir adet içindir ve tahminîdir. Görseller aynı ölçekte değildir. Vida, rulman ve pim gibi küçük parçalar burada yer almaz.

### Gövde ve şasi

| Görsel | Parça | Adet | Malzeme | Kütle | Görevi | 3B dosya |
|---|---|---|---|---|---|---|
| <img src="web/gorseller/parca/hull.jpg" width="140" alt="Gövde"> | Gövde | 1 | Alüminyum 5083, lazer kesim ve kaynak | 15,5 kg | Bataryayı ve elektroniği taşır. | [STEP](robot_3b/parcalar/hull.step) |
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

### Güvenlik donanımı

| Görsel | Parça | Adet | Malzeme | Kütle | Görevi | 3B dosya |
|---|---|---|---|---|---|---|
| <img src="web/gorseller/parca/bumper_front.jpg" width="140" alt="Ön temas tamponu"> | Ön temas tamponu | 1 | Hazır parça, metalsiz köpük | 0,25 kg | Önden teması algılamak içindir. | Satın alınır |
| <img src="web/gorseller/parca/bumper_rear.jpg" width="140" alt="Arka temas tamponu"> | Arka temas tamponu | 1 | Hazır parça, 800 mm | 0,9 kg | Arkadan teması algılamak içindir. | Satın alınır |
| <img src="web/gorseller/parca/bumper_bar.jpg" width="140" alt="Tampon taşıyıcısı"> | Tampon taşıyıcısı | 1 | Alüminyum 6061, kaynaklı | 1,1 kg | Arka tamponu gövdeye bağlar. | [STEP](robot_3b/parcalar/bumper_bar.step) |
| <img src="web/gorseller/parca/radio_stop.jpg" width="140" alt="Kablosuz stop alıcısı"> | Kablosuz stop alıcısı | 1 | Hazır parça, 24 V, IP67 | 0,4 kg | Uzaktan durdurma içindir. | Satın alınır |
| <img src="web/gorseller/parca/fuse.jpg" width="140" alt="Ana sigorta"> | Ana sigorta | 1 | Hazır parça, Class T, 60 A | 0,4 kg | Kısa devrede akımı kesmek içindir. | Satın alınır |
| <img src="web/gorseller/parca/isolator.jpg" width="140" alt="Ana şalter"> | Ana şalter | 1 | Hazır parça, 48 V DC, 250 A | 0,45 kg | Bataryayı ayırır ve kilitlenir. | Satın alınır |
| <img src="web/gorseller/parca/lifting_eye.jpg" width="140" alt="Kaldırma halkası"> | Kaldırma halkası | 4 | Hazır parça, DIN 580 M10 | 0,09 kg | Vinçle kaldırma içindir. | Satın alınır |
| <img src="web/gorseller/parca/prop.jpg" width="140" alt="Panel bakım desteği"> | Panel bakım desteği | 1 | Çelik, kaynaklı | 0,6 kg | Bakımda paneli açık tutmak içindir. | [STEP](robot_3b/parcalar/prop.step) |

## Harita ve arazi listesi

![Örnek harita](web/gorseller/harita.jpg)

Bu haritadaki veri **hayalîdir**, gerçek bir yeri göstermez. Her kare 50 metredir. Yeşil kareler ayrıntılı etüde değer ön adayları, sarıdan kırmızıya renkler artan dozu, mor kareler ve ünlemler mayın, kimyasal veya biyolojik şüpheyi gösterir. Yıl çubuğu Cs-137 azaldıkça sınıfların nasıl değiştiğini gösterir.

## Klasörler

- `robot_3b/`: robotun STEP modeli, `parcalar/` içinde üretilecek parçaların çoğu ayrı STEP dosyası olarak
- `web/`: saha merkezi sayfası (hayalî örnek veriyle), görseller ve videolar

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

“Modele eklendi” parçanın çizildiğini gösterir, denendiğini değil. Değerler hesap veya bilgisayar testidir, gerçek parçada ölçülmedi.

| Konu | Modeldeki durum | Karar veya kontrol | Durum |
|---|---|---|---|
| Batarya | Kutup kapakları, 60 A ana sigorta, kilitli şalter ve lastik altlık eklendi | Kablo kesiti, sigorta seçimi, elektrik mühendisi onayı | Modele eklendi |
| İtme kuvveti | Yaklaşık 1.240 N (hesap). Ön ve arka tampon ile kablosuz stop eklendi; yanlar algılamıyor | Seri durdurma devresi, tork sınırı, durma mesafesi ölçümü | Modele eklendi |
| Panel kapanması | Yaklaşık 630 N sıkıştırma (hesap). Bakım desteği eklendi | Motor sürücüde 150 N kapanma sınırı | Kısmen eklendi |
| Menteşe ve piston pimleri | Uzun, pullu ve kopilyalı pimler eklendi | Montaj ve titreşim kontrolü | Modele eklendi |
| Ön kol | Motor mili iki M8 çapraz cıvatayla kilitlendi | Cıvata dayanımı | Modele eklendi |
| Kaldırma | Yaklaşık 162,5 kg. Dört M10 halka eklendi; çerçevede çapraz iki halkaya 1.210'ar N yükte güvenlik katsayısı 3,33, hedef 3 (bilgisayar testi) | Diş ve kaynak hesabı, deneme kaldırışı | Modele eklendi |
| Çamurluklar | Cıvatalandı, dört “BASMAYIN” etiketi eklendi | Etiketlerin sahada okunurluğu | Modele eklendi |
| Arka tampon | 500 N yaslanmada güvenlik katsayısı 3,51, hedef 2 (bilgisayar testi) | Çarpma yükü | Kısmen denendi |
| Şasi | 6,9 kN dikey ve 1,7 kN yanal yükte güvenlik katsayısı 1,38, hedef 1,3 (bilgisayar testi) | Kaynak ve cıvata hesabı, yorulma | Kısmen denendi |
| Sensör direği | 550 N yanal yükte güvenlik katsayısı 1,74, hedef 1,3 (bilgisayar testi) | Rüzgâr ve titreşim | Kısmen denendi |
| Devrilme | Yanda yaklaşık 54°, önde ve arkada 45° (153 kg'lık önceki sürümün durağan hesabı) | Yeni kütleyle hesap, hareket ve eğim testi | Yeniden hesaplanacak |
| Cıvatalı bağlantılar | Batarya kayışı, motor, çamurluk, panel ve kamera vidaları modelde var | Dayanım ve sıkma torku | Denenmedi |
| Sensörler ve alarm yazılımı | Kalibre edilmedi, ESP32'de derlenmedi | Kalibrasyon ve saha testi | Denenmedi |

## Kalan güvenlik eksikleri

- Seri durdurma devresi, motor tork sınırı ve panel kapanma sınırı henüz yapılmadı; bir elektrik mühendisi kontrol etmelidir.
- Robotun yanları teması algılamaz.
- Tamponların yetmesi durma mesafesine bağlıdır, düşük hızda ölçülmelidir.
- Robot elle kaldırılmaz, çamurluklara basılmaz.

## Makale (ön baskı)

Bu proje ile KURT 1625 aynı makalede ele alındı: Selçuk Dikici, *Simulation-Based Design of Unarmed Tracked Robots for Radiation Survey and Hazard Marking in Civil Protection*, 30 Aralık 2026: [PDF, İngilizce](https://github.com/selcukdikici1625-svg/kurt-1625/blob/main/docs/preprint-survey-robots.pdf) · DOI: [10.5281/zenodo.25772966](https://doi.org/10.5281/zenodo.25772966)

Hakem değerlendirmesinden geçmemiştir. Claude (Anthropic) desteğiyle hazırlanmıştır.
