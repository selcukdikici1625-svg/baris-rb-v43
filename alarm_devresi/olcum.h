// Barış RB V43 - ölçüm ve alarm mantığı (donanımdan bağımsız, bilgisayarda test edilebilir)
#pragma once
#include <stdint.h>

// SBM-20 için tipik değer. Kaynaklar 1 uSv/h için 150-220 CPM arasında değişir;
// cihaz kalibre edilene kadar sonuçlar YAKLAŞIKTIR.
static const float USV_PER_CPM = 0.0057f;
static const float OLU_ZAMAN_S = 190e-6f;      // SBM-20, 400 V
static const float DOYMA_ORANI = 0.30f;        // sayım x ölü zaman bunu aşarsa ölçek aşımı

enum Seviye : uint8_t {
  NORMAL = 0,        // < 0,3 uSv/h
  DIKKAT = 1,        // >= 0,3  doğal düzeyin üstünde (proje seçimi)
  GIDA_KISITI = 2,   // >= 1    IAEA OIL3
  TASINMA = 3,       // >= 25   IAEA OIL2 (reaktör durduktan 10 gün sonra)
  ACIL = 4,          // >= 100  IAEA OIL2 (ilk 10 gün); 1000'de OIL1 tahliye
  ARIZA = 5          // dedektör güvenilmez: ASLA "temiz" sayılmaz
};

struct Olcum { float cpm; float usv; bool olcek_asimi; bool ariza; };

// pencere_s saniyede sayılan darbeden doz hızı
inline Olcum hesapla(uint32_t darbe, float pencere_s) {
  Olcum o{0, 0, false, false};
  if (pencere_s <= 0) { o.ariza = true; return o; }
  float m = darbe / pencere_s;                        // ölçülen sayım/s
  // Doğal fon ~20 CPM. 60 s boyunca sıfır darbe: kopuk tüp, HV yok ya da tam doyma.
  if (darbe == 0 && pencere_s >= 60) { o.ariza = true; return o; }
  float x = m * OLU_ZAMAN_S;
  if (x > DOYMA_ORANI) { o.olcek_asimi = true; x = DOYMA_ORANI; m = x / OLU_ZAMAN_S; }
  float n = m / (1.0f - x);                           // ölü zaman düzeltmesi
  o.cpm = n * 60.0f;
  o.usv = o.cpm * USV_PER_CPM;
  return o;
}

inline Seviye esik(float u) {
  return u >= 100 ? ACIL : u >= 25 ? TASINMA : u >= 1 ? GIDA_KISITI : u >= 0.3f ? DIKKAT : NORMAL;
}

// Yükselirken hemen, düşerken eşiğin %80'inin altında iner (alarmın titremesini önler)
inline Seviye guncelle(Seviye onceki, const Olcum& o) {
  if (o.olcek_asimi) return ACIL;
  if (o.ariza) return ARIZA;
  Seviye yeni = esik(o.usv);
  if (onceki == ARIZA || yeni >= onceki) return yeni;
  Seviye inis = esik(o.usv / 0.8f);
  return inis < onceki ? inis : onceki;
}
