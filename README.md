# Barış RB V43

Radyoaktif serpinti alarm devresi ve arazi haritası. Tasarımcı: **Selçuk Dikici**, Endüstri Mühendisi.

Robot silahsızdır. Şüpheli mayın, kimyasal veya biyolojik noktayı yalnızca işaretler; dokunmaz, teşhis koymaz.

> **Prototip taslağıdır, üretime hazır değildir.** Hiçbir parçası üretilip denenmedi. İşaretsiz alan güvenli demek değildir; robot mayınları kaçırabilir ve yaklaşık 156 kg ağırlığıyla mayını patlatabilir.

## Lisans

Endüstriyel ve ticari kullanımı **yasaktır**. Türkiye Cumhuriyeti kamu kurumları **ücretsiz** kullanabilir. Diğer kullanımlar yazılı izne bağlıdır. Ayrıntı: [LICENSE](LICENSE).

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
