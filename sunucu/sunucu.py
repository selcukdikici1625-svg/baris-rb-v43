#!/usr/bin/env python3
"""Barış RB V43 harita sunucusu. Yalnız Python 3.9+ standart kütüphanesi gerekir.

  python3 sunucu.py cihaz-ekle RBV43-01        cihaz anahtarı üretir
  python3 sunucu.py calistir                   http://127.0.0.1:8043
  python3 sunucu.py supheler                   açık şüpheli noktaları listeler
  python3 sunucu.py temizle 12 --uzman "Ad" --belge "Rapor no"
Şüpheli nokta yalnız adı ve belgesi olan bir uzman kararıyla kapanır, asla kendiliğinden değil.
"""
import argparse, csv, hashlib, hmac, io, json, math, os, secrets, sqlite3
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

KOK = Path(__file__).resolve().parent
VT = os.environ.get("BARIS_VT", str(KOK / "baris.db"))
HUCRE_M = 50            # arazi karesi kenarı
EN_AZ_OLCUM = 5         # bundan az ölçümle karar verilmez
ADAY_ESIK = 0.3         # uSv/h, proje seçimi
YARI_OMUR = 30.17       # yıl, Cs-137
FON = 0.10              # uSv/h, varsayılan doğal fon
SUPHE = {"mayin": "Mayın / patlayıcı", "kimyasal": "Kimyasal kalıntı", "biyolojik": "Biyolojik kalıntı"}
UYARI = "İşaretsiz veya düşük dozlu alan güvenli demek değildir. Yerleşim kararı yetkili kurum etüdüyle verilir."


def bagla():
    v = sqlite3.connect(VT, timeout=10)
    v.row_factory = sqlite3.Row
    v.execute("PRAGMA journal_mode=WAL")
    v.executescript("""
    CREATE TABLE IF NOT EXISTS cihaz(ad TEXT PRIMARY KEY, anahtar TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS olcum(id INTEGER PRIMARY KEY, cihaz TEXT, sira INTEGER, zaman TEXT,
      enlem REAL, boylam REAL, hdop REAL, doz REAL, olcek_asimi INTEGER, ariza INTEGER, UNIQUE(cihaz, sira));
    CREATE TABLE IF NOT EXISTS suphe(id INTEGER PRIMARY KEY, cihaz TEXT, sira INTEGER, zaman TEXT, enlem REAL,
      boylam REAL, tur TEXT, notu TEXT, durum TEXT DEFAULT 'açık', uzman TEXT, belge TEXT, kapanis TEXT);""")
    return v


def hucre(enlem, boylam):
    """~50 m kare: enlem dilimi, sonra o dilime göre boylam adımı."""
    de = HUCRE_M / 111320
    i = math.floor(enlem / de)
    db = HUCRE_M / (111320 * max(0.01, math.cos(math.radians((i + .5) * de))))
    return i, math.floor(boylam / db), de, db


def komsular(enlem, boylam):
    de = HUCRE_M / 111320
    cikti = set()
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            e = enlem + a * de
            db = hucre(e, boylam)[3]
            cikti.add(hucre(e, boylam + b * db)[:2])
    return cikti


def yil_bekle(doz):
    """Yalnız Cs-137 fiziksel bozunmasıyla ADAY_ESIK altına inme süresi (yıl)."""
    if doz < ADAY_ESIK:
        return 0
    return math.ceil(YARI_OMUR * math.log2((doz - FON) / (ADAY_ESIK - FON)))


def araziler(v):
    kare = {}
    for r in v.execute("SELECT * FROM olcum WHERE hdop<=5"):
        i, j, de, db = hucre(r["enlem"], r["boylam"])
        kare.setdefault((i, j), dict(de=de, db=db, o=[]))["o"].append(r)
    supheli = {}
    for s in v.execute("SELECT * FROM suphe WHERE durum='açık'"):
        i, j, de, db = hucre(s["enlem"], s["boylam"])
        kare.setdefault((i, j), dict(de=de, db=db, o=[]))
        for n in komsular(s["enlem"], s["boylam"]):
            supheli.setdefault(n, set()).add(SUPHE[s["tur"]])
    for (i, j), h in sorted(kare.items()):
        gecerli = [r for r in h["o"] if not r["ariza"]]
        asim = any(r["olcek_asimi"] for r in gecerli)
        enb = max((r["doz"] for r in gecerli), default=None)      # temkinli: en yüksek değer
        if (i, j) in supheli: sinif = "Şüpheli"
        elif asim or (enb or 0) >= 100: sinif = "Acil tahliye düzeyi"
        elif (enb or 0) >= 25: sinif = "Yerleşime kapalı"
        elif (enb or 0) >= 1: sinif = "Gıda ve su kısıtı"
        elif len(gecerli) < EN_AZ_OLCUM: sinif = "Yetersiz ölçüm"
        elif enb >= ADAY_ESIK: sinif = "İzlenecek"
        else: sinif = "Yaşam alanı ön adayı"
        yield dict(arazi=f"A{i}_{j}", enlem=round((i + .5) * h["de"], 6), boylam=round((j + .5) * h["db"], 6),
                   sinif=sinif, en_yuksek_doz=enb, olcek_asimi=asim, olcum_sayisi=len(gecerli),
                   bekleme_yili=None if asim or enb is None or (i, j) in supheli else yil_bekle(enb),
                   suphe=", ".join(sorted(supheli.get((i, j), []))),
                   son_olcum=max((r["zaman"] for r in h["o"]), default=None),
                   kutu=[i * h["de"], j * h["db"], (i + 1) * h["de"], (j + 1) * h["db"]])


def dogrula(d):
    def sayi(ad, alt, ust):
        x = d.get(ad)
        if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x) or not alt <= x <= ust:
            raise ValueError(f"{ad} geçersiz")
        return x
    e, b = sayi("enlem", -85, 85), sayi("boylam", -180, 180)
    if e == 0 and b == 0: raise ValueError("GPS konumu yok")
    sira = sayi("sira", 1, 2**53)
    if not isinstance(sira, int): raise ValueError("sira geçersiz")
    z = datetime.fromisoformat(str(d.get("zaman")).replace("Z", "+00:00"))
    if z.tzinfo is None: raise ValueError("zaman dilimi yok")
    if z > datetime.now(timezone.utc) + timedelta(minutes=5): raise ValueError("zaman gelecekte")
    s = d.get("supheler", [])
    if not isinstance(s, list) or len(s) > 3 or any(not isinstance(x, str) or x not in SUPHE for x in s):
        raise ValueError("supheler geçersiz")
    for ad in ("olcek_asimi", "ariza"):
        if not isinstance(d.get(ad, False), bool): raise ValueError(f"{ad} geçersiz")
    return (sira, z.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), e, b, sayi("hdop", 0, 100),
            sayi("doz", 0, 1e7), int(d.get("olcek_asimi", False)), int(d.get("ariza", False))), s


class Istek(BaseHTTPRequestHandler):
    timeout = 15

    def yaz(self, kod, govde, tur="application/json; charset=utf-8", ek=()):
        if not isinstance(govde, bytes):
            govde = (govde if isinstance(govde, str) else json.dumps(govde, ensure_ascii=False)).encode()
        self.send_response(kod)
        for a, b in (("Content-Type", tur), ("Content-Length", len(govde)),
                     ("X-Content-Type-Options", "nosniff"), *ek):
            self.send_header(a, str(b))
        self.end_headers()
        self.wfile.write(govde)

    def do_GET(self):
        yol = self.path.split("?")[0]
        if yol == "/":
            return self.yaz(200, (KOK / "statik/index.html").read_bytes(), "text/html; charset=utf-8")
        v = bagla()
        try:
            if yol == "/api/araziler.geojson":
                oz = [dict(type="Feature", properties={k: x for k, x in a.items() if k != "kutu"},
                           geometry=dict(type="Polygon", coordinates=[[[a["kutu"][1], a["kutu"][0]],
                               [a["kutu"][3], a["kutu"][0]], [a["kutu"][3], a["kutu"][2]],
                               [a["kutu"][1], a["kutu"][2]], [a["kutu"][1], a["kutu"][0]]]])) for a in araziler(v)]
                return self.yaz(200, dict(type="FeatureCollection", uyari=UYARI, features=oz))
            if yol == "/api/supheler.geojson":
                oz = [dict(type="Feature", properties=dict(id=s["id"], tur=SUPHE[s["tur"]], zaman=s["zaman"], notu=s["notu"]),
                           geometry=dict(type="Point", coordinates=[s["boylam"], s["enlem"]]))
                      for s in v.execute("SELECT * FROM suphe WHERE durum='açık'")]
                return self.yaz(200, dict(type="FeatureCollection", uyari=UYARI, features=oz))
            if yol == "/api/araziler.csv":
                f = io.StringIO(); w = csv.writer(f)
                alan = ["arazi", "enlem", "boylam", "sinif", "en_yuksek_doz", "olcek_asimi", "olcum_sayisi",
                        "bekleme_yili", "suphe", "son_olcum"]
                w.writerow(alan)
                for a in araziler(v): w.writerow([a[k] for k in alan])
                return self.yaz(200, "\ufeff" + f.getvalue(), "text/csv; charset=utf-8",
                                [("Content-Disposition", "attachment; filename=araziler.csv")])
            self.yaz(404, {"hata": "bulunamadı"})
        finally:
            v.close()

    def do_POST(self):
        if self.path != "/api/olcum": return self.yaz(404, {"hata": "bulunamadı"})
        try: n = int(self.headers.get("Content-Length", 0))
        except ValueError: n = 0
        if not 0 < n <= 4096:
            self.close_connection = True
            return self.yaz(413, {"hata": "gövde boyutu"})
        govde, cihaz = self.rfile.read(n), self.headers.get("X-Cihaz", "")
        v = bagla()
        try:
            r = v.execute("SELECT anahtar FROM cihaz WHERE ad=?", (cihaz,)).fetchone()
            bek = hmac.new((r["anahtar"] if r else "yok").encode(), govde, hashlib.sha256).hexdigest()
            if not hmac.compare_digest(bek.encode(), self.headers.get("X-Imza", "").encode()) or not r:
                return self.yaz(401, {"hata": "imza geçersiz"})
            try:
                d = json.loads(govde)
                if not isinstance(d, dict) or d.get("cihaz") != cihaz: raise ValueError("cihaz uyuşmuyor")
                deger, supheler = dogrula(d)
            except (ValueError, TypeError, OverflowError) as h:
                return self.yaz(400, {"hata": str(h)})
            try:
                with v:
                    v.execute("INSERT INTO olcum(cihaz,sira,zaman,enlem,boylam,hdop,doz,olcek_asimi,ariza) "
                              "VALUES(?,?,?,?,?,?,?,?,?)", (cihaz, *deger))
                    for s in supheler:
                        v.execute("INSERT INTO suphe(cihaz,sira,zaman,enlem,boylam,tur,notu) VALUES(?,?,?,?,?,?,?)",
                                  (cihaz, *deger[:4], s, str(d.get("not", ""))[:200]))
            except sqlite3.IntegrityError:
                return self.yaz(200, {"durum": "zaten kayıtlı"})
            self.yaz(201, {"durum": "kaydedildi"})
        finally:
            v.close()

    def log_message(self, *a): pass


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    alt = p.add_subparsers(dest="is_", required=True)
    alt.add_parser("cihaz-ekle").add_argument("ad")
    c = alt.add_parser("calistir"); c.add_argument("--adres", default="127.0.0.1"); c.add_argument("--port", type=int, default=8043)
    alt.add_parser("supheler")
    t = alt.add_parser("temizle"); t.add_argument("id", type=int); t.add_argument("--uzman", required=True); t.add_argument("--belge", required=True)
    a = p.parse_args(); v = bagla()
    if a.is_ == "cihaz-ekle":
        k = secrets.token_hex(24)
        with v: v.execute("INSERT INTO cihaz VALUES(?,?)", (a.ad, k))
        print(k)
    elif a.is_ == "supheler":
        for s in v.execute("SELECT * FROM suphe WHERE durum='açık'"):
            print(s["id"], s["zaman"], s["enlem"], s["boylam"], SUPHE[s["tur"]], s["notu"], sep="\t")
    elif a.is_ == "temizle":
        if not a.uzman.strip() or not a.belge.strip(): p.error("uzman ve belge boş olamaz")
        with v:
            n = v.execute("UPDATE suphe SET durum='kapalı',uzman=?,belge=?,kapanis=? WHERE id=? AND durum='açık'",
                          (a.uzman, a.belge, datetime.now(timezone.utc).isoformat(), a.id)).rowcount
        print("kapatıldı" if n else "açık kayıt bulunamadı")
    else:
        v.close()
        print(f"http://{a.adres}:{a.port}", flush=True)
        ThreadingHTTPServer((a.adres, a.port), Istek).serve_forever()


if __name__ == "__main__":
    main()
