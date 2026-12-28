#!/usr/bin/env python3
"""Sunucuyu denemek için HAYALÎ veri yollar (0° K, 0° D yakınında, açık denizde).
Kullanım: python3 ornek_veri.py http://127.0.0.1:8043 RBV43-01 ANAHTAR"""
import hashlib, hmac, json, math, random, sys, urllib.request
from datetime import datetime, timezone
url, cihaz, anahtar = sys.argv[1:4]
random.seed(43); n = 0
for i in range(8):
    for j in range(8):
        for _ in range(5):
            n += 1
            e, b = (i + random.uniform(.1, .9)) * 50 / 111320, (j + random.uniform(.1, .9)) * 50 / 111320
            doz = .1 + 60 * math.exp(-((i - 6) ** 2 + (j - 6) ** 2) / 2.2) + random.uniform(0, .05)
            d = dict(cihaz=cihaz, sira=n, zaman=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), enlem=e, boylam=b, hdop=1.1, doz=round(doz, 3))
            if n == 73: d["supheler"] = ["mayin"]
            g = json.dumps(d).encode()
            r = urllib.request.Request(url + "/api/olcum", g, {"X-Cihaz": cihaz, "X-Imza": hmac.new(anahtar.encode(), g, hashlib.sha256).hexdigest()})
            urllib.request.urlopen(r).read()
print(n, "örnek ölçüm gönderildi")
