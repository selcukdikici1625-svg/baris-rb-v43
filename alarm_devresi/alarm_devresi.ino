// Barış RB V43 - Radyoaktif serpinti alarm devresi
// Tasarımcı: Selçuk Dikici, Endüstri Mühendisi
// Kart: ESP32 DevKit (Arduino-ESP32 3.x) | Kütüphane: TinyGPSPlus
#include <WiFi.h>
#include <WiFiClientSecure.h>
#include <HTTPClient.h>
#include <TinyGPSPlus.h>
#include <Preferences.h>
#include "mbedtls/md.h"
#include "ayarlar.h"
#include "olcum.h"

const int P_GEIGER = 34, P_YESIL = 25, P_SARI = 26, P_KIRMIZI = 27;
const int P_SIREN = 13, P_SUSTUR = 32, P_PIL = 35, P_GPS_RX = 16, P_GPS_TX = 17;

volatile uint32_t darbe = 0;
void IRAM_ATTR say() { darbe = darbe + 1; }

TinyGPSPlus gps;
Preferences kayit;
uint32_t kova[60] = {0};           // son 60 saniye, saniyelik kovalar
int k = 0, dolu = 0;
Seviye seviye = NORMAL;
Olcum son{0, 0, false, false};
uint32_t sira = 0, sonSaniye = 0, sonGonder = 0, susturBitis = 0;
bool susturuldu = false;
Seviye susturSeviye = NORMAL;

String imzala(const String& g) {
  uint8_t h[32]; char s[65];
  mbedtls_md_hmac(mbedtls_md_info_from_type(MBEDTLS_MD_SHA256),
    (const uint8_t*)ANAHTAR, strlen(ANAHTAR), (const uint8_t*)g.c_str(), g.length(), h);
  for (int i = 0; i < 32; i++) sprintf(s + 2 * i, "%02x", h[i]);
  return String(s);
}

void saniyelik() {
  noInterrupts(); uint32_t d = darbe; darbe = 0; interrupts();
  kova[k] = d; k = (k + 1) % 60; if (dolu < 60) dolu++;
  uint32_t t60 = 0, t5 = 0;
  for (int i = 0; i < dolu; i++) t60 += kova[i];
  int hizli = min(5, dolu);
  for (int i = 1; i <= hizli; i++) t5 += kova[(k - i + 60) % 60];
  Olcum yavas = hesapla(t60, dolu), ani = hesapla(t5, hizli);
  // Kısa pencere yalnız belirgin artışta devreye girer; düşük sayımda gürültülüdür
  if (dolu < 15 && t5 < 30 && !ani.olcek_asimi) return;   // ilk saniyelerde tek darbeyle karar verme
  son = (ani.olcek_asimi || (t5 >= 30 && ani.usv > 2 * yavas.usv)) ? ani : yavas;
  seviye = guncelle(seviye, son);
}

void uyarilar() {
  uint32_t t = millis();
  static bool onceki = HIGH;                       // yalnız yeni basış sayılır, takılı düğme susturamaz
  bool dugme = digitalRead(P_SUSTUR), basildi = dugme == LOW && onceki == HIGH;
  onceki = dugme;
  if (basildi && !susturuldu) {
    susturuldu = true; susturBitis = t + 120000; susturSeviye = seviye;
  }
  // Susturma 2 dakika sürer ve seviye yükselirse hemen kalkar
  if (susturuldu && ((int32_t)(t - susturBitis) >= 0 || seviye > susturSeviye)) susturuldu = false;
  digitalWrite(P_YESIL, seviye == NORMAL && dolu >= 60);
  digitalWrite(P_SARI, seviye == DIKKAT || seviye == GIDA_KISITI || (seviye == ARIZA && t / 250 % 2));
  digitalWrite(P_KIRMIZI, seviye == TASINMA || (seviye == ACIL && t / 150 % 2) || (seviye == ARIZA && !(t / 250 % 2)));
  bool ses = false;
  switch (seviye) {
    case GIDA_KISITI: ses = t % 5000 < 150; break;
    case TASINMA:     ses = t % 1000 < 300; break;
    case ACIL:        ses = t % 300 < 200; break;
    case ARIZA:       ses = t % 3000 < 80; break;
    default: break;
  }
  digitalWrite(P_SIREN, ses && !susturuldu);
}

void gonder() {
  if (dolu < 60 || WiFi.status() != WL_CONNECTED || strlen(KOK_CA) == 0) return;
  if (!gps.location.isValid() || gps.location.age() > 3000 || !gps.date.isValid()
      || !gps.hdop.isValid() || gps.date.year() < 2025) return;
  char z[24], g[320];
  snprintf(z, sizeof z, "%04d-%02d-%02dT%02d:%02d:%02dZ", gps.date.year(), gps.date.month(),
           gps.date.day(), gps.time.hour(), gps.time.minute(), gps.time.second());
  kayit.putUInt("sira", ++sira);
  snprintf(g, sizeof g,
    "{\"cihaz\":\"%s\",\"sira\":%lu,\"zaman\":\"%s\",\"enlem\":%.6f,\"boylam\":%.6f,"
    "\"hdop\":%.1f,\"doz\":%.3f,\"olcek_asimi\":%s,\"ariza\":%s,\"pil_v\":%.2f}",
    CIHAZ, (unsigned long)sira, z, gps.location.lat(), gps.location.lng(), gps.hdop.hdop(),
    son.usv, son.olcek_asimi ? "true" : "false", son.ariza ? "true" : "false",
    analogReadMilliVolts(P_PIL) * 2 / 1000.0);
  String govde(g);
  WiFiClientSecure tls; tls.setCACert(KOK_CA);
  HTTPClient http; http.setConnectTimeout(3000); http.setTimeout(3000);
  if (!http.begin(tls, SUNUCU)) return;
  http.addHeader("Content-Type", "application/json");
  http.addHeader("X-Cihaz", CIHAZ);
  http.addHeader("X-Imza", imzala(govde));
  Serial.printf("gonderim: %d\n", http.POST(govde));
  http.end();
}

// Ağ işi ayrı çekirdekte: bağlantı takılsa da alarm çalışmaya devam eder
void agGorevi(void*) {
  for (;;) {
    if (WiFi.status() != WL_CONNECTED) { WiFi.reconnect(); vTaskDelay(pdMS_TO_TICKS(5000)); }
    if (millis() - sonGonder >= 10000) { sonGonder = millis(); gonder(); }
    vTaskDelay(pdMS_TO_TICKS(100));
  }
}

void setup() {
  Serial.begin(115200);
  for (int p : {P_YESIL, P_SARI, P_KIRMIZI, P_SIREN}) pinMode(p, OUTPUT);
  pinMode(P_SUSTUR, INPUT_PULLUP);
  pinMode(P_GEIGER, INPUT);                        // harici 10k pull-up
  Serial2.begin(9600, SERIAL_8N1, P_GPS_RX, P_GPS_TX);
  kayit.begin("baris"); sira = kayit.getUInt("sira", 0);
  for (int p : {P_YESIL, P_SARI, P_KIRMIZI, P_SIREN}) { digitalWrite(p, HIGH); delay(300); digitalWrite(p, LOW); }
  attachInterrupt(digitalPinToInterrupt(P_GEIGER), say, FALLING);
  WiFi.mode(WIFI_STA); WiFi.begin(WIFI_AD, WIFI_SIFRE);
  xTaskCreatePinnedToCore(agGorevi, "ag", 12288, nullptr, 1, nullptr, 0);
  sonSaniye = millis();
}

void loop() {
  while (Serial2.available()) gps.encode(Serial2.read());
  if (millis() - sonSaniye >= 1000) { sonSaniye += 1000; saniyelik(); }
  uyarilar();
}
