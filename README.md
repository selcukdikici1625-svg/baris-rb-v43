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

## Harita ve arazi listesi

![Örnek harita](web/gorseller/harita.jpg)

Bu haritadaki veri **hayalîdir**, gerçek bir yeri göstermez. Her kare 50 metredir. Yeşil kareler ayrıntılı etüde değer ön adayları, sarıdan kırmızıya renkler artan dozu, mor kareler ve ünlemler mayın, kimyasal veya biyolojik şüpheyi gösterir. Yıl çubuğu Cs-137 azaldıkça sınıfların nasıl değiştiğini gösterir.

## Klasörler

- `robot_3b/`: robotun STEP modeli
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

## Robotun bilinen güvenlik eksikleri

Yapımdan önce giderilmeli ve yetkin bir mühendise kontrol ettirilmelidir:

- Batarya kutup kapakları, ana sigorta ve kilitlenebilir şalter yok; kısa devre ve yangın riski var.
- İnsanı algılayan veya temasla durduran donanım ve kablosuz acil stop yok.
- Güneş paneli kapanırken eli sıkıştırabilir; menteşe ve piston pimleri kilitlenmiyor.
- Yük değeri belli kaldırma halkaları yok. Robot elle kaldırılmamalıdır.
- Ön kolun motor mili kilitli değil, kol düşebilir.
- Çamurlukların üzerine basılmamalıdır.
