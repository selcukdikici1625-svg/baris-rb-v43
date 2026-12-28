import csv, hashlib, hmac, io, json, os, subprocess, sys, tempfile, time, urllib.error, urllib.request
from collections import Counter
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),"../sunucu/")
env={**os.environ,"BARIS_VT":tempfile.mkdtemp()+"/t.db"}
run=lambda *a:subprocess.run([sys.executable,S+a[0],*a[1:]],env=env,capture_output=True,text=True,check=True).stdout.strip()
k=run("sunucu.py","cihaz-ekle","T1"); U="http://127.0.0.1:8944"
p=subprocess.Popen([sys.executable,S+"sunucu.py","calistir","--port","8944"],env=env)
def post(d,imza=None):
    g=json.dumps(d).encode(); r=urllib.request.Request(U+"/api/olcum",g,{"X-Cihaz":"T1","X-Imza":imza or hmac.new(k.encode(),g,hashlib.sha256).hexdigest()})
    try: return urllib.request.urlopen(r).status
    except urllib.error.HTTPError as e: return e.code
get=lambda y:urllib.request.urlopen(U+y).read().decode("utf-8-sig")
try:
    time.sleep(1); print(run("ornek_veri.py",U,"T1",k))
    c=Counter(f["properties"]["sinif"] for f in json.loads(get("/api/araziler.geojson"))["features"]); print(dict(c))
    assert sum(c.values())==64 and c["Şüpheli"]==9
    d=dict(cihaz="T1",sira=9001,zaman="2026-12-01T10:00:00Z",enlem=.01,boylam=.01,hdop=1,doz=.1)
    assert post(d,"0"*64)==401; assert post({**d,"enlem":99})==400; assert post({**d,"doz":float("nan")})==400
    assert post({**d,"supheler":[["x"]]})==400; assert post({**d,"zaman":"2099-01-01T00:00:00Z"})==400
    assert post(d)==201; assert post(d)==200
    assert post({**d,"sira":9002,"enlem":.02,"olcek_asimi":True})==201
    r=list(csv.DictReader(io.StringIO(get("/api/araziler.csv")))); assert len(r)==66
    assert [x for x in r if x["olcek_asimi"]=="True"][0]["sinif"]=="Acil tahliye düzeyi"
    assert sum(x["sinif"]=="Yetersiz ölçüm" for x in r)==1
    run("sunucu.py","temizle","1","--uzman","Deneme","--belge","R-1")
    c=Counter(x["sinif"] for x in csv.DictReader(io.StringIO(get("/api/araziler.csv")))); assert c["Şüpheli"]==0
    print("sunucu testleri tamam")
finally: p.terminate()
