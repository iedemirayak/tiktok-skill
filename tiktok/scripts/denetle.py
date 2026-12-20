"""TikTok ön denetimi (standart kütüphane + ffmpeg).

  python denetle.py --metin metin.md [--marka tiktok-marka.json]
                                                     "## TikTok" bölümündeki açıklamayı denetler
  python denetle.py --video video.mp4 --kare klasor  teknik denetim + güvenli alan kareleri

HATA varsa çıkış kodu 1 olur.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

GENEL_ETIKET = {"#fyp", "#foryou", "#foryoupage", "#keşfet", "#kesfet", "#viral"}

sonuc = []


def ekle(tur, mesaj):
    sonuc.append(tur)
    print(f"{tur:6} {mesaj}")


def kucult(s):
    return s.replace("İ", "i").replace("I", "ı").lower()


def metin_denetle(yol, yasak):
    icerik = yol.read_text(encoding="utf-8-sig")
    bolum = re.search(r"^## TikTok\b.*?(?=^## |\Z)", icerik, re.M | re.S)
    if not bolum:
        return ekle("HATA", "'## TikTok' bölümü yok")
    blok = re.search(r"```[^\n]*\n(.*?)```", bolum.group(), re.S)
    if not blok or not blok.group(1).strip():
        return ekle("HATA", "TikTok bölümünde açıklama bloğu yok")
    metin = blok.group(1).strip()
    kucuk = kucult(metin)

    n = len(metin)
    if n > 2200:
        ekle("HATA", f"Açıklama {n} karakter (üst sınır 2200)")
    elif not 150 <= n <= 400:
        ekle("UYARI", f"Açıklama {n} karakter (hedef 150-400)")
    else:
        ekle("TAMAM", f"Açıklama {n} karakter")

    etiketler = re.findall(r"#\w+", kucuk)
    if len(etiketler) > 5:
        ekle("HATA", f"{len(etiketler)} etiket var (en fazla 5)")
    elif len(etiketler) < 3:
        ekle("UYARI", f"{len(etiketler)} etiket var (hedef 3-5)")
    else:
        ekle("TAMAM", f"{len(etiketler)} etiket")
    for e in sorted(GENEL_ETIKET & set(etiketler)):
        ekle("UYARI", f"Genel etiket: {e}")

    for y in yasak:
        if kucult(y) in kucuk:
            ekle("HATA", f"Kullanılmayan ifade: {y}")
    if re.search(r"\byoruma?\b[^.\n]{0,30}\byaz", kucuk) and re.search(r"\bdm\b|mesaj", kucuk):
        ekle("HATA", "Instagram çağrısı kalmış: TikTok'un otomatik mesajı yorumla çalışmaz")
    if "profil" in kucuk and re.search(r"bağlantı|link", kucuk):
        ekle("UYARI", "Profil bağlantısı geçiyor: bağlantının profilde göründüğünü doğrula")
    for alan in ("Tanıtım içeriği", "Yapay zeka etiketi", "Müzik", "Çağrı uyumu"):
        if alan not in bolum.group():
            ekle("HATA", f"Bölümde eksik: {alan}")


def video_denetle(yol, kare):
    cikti = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,codec_name,width,height:format=duration",
         "-of", "json", str(yol)], capture_output=True, text=True, encoding="utf-8")
    if cikti.returncode:
        return ekle("HATA", f"Video okunamadı: {cikti.stderr.strip()}")
    veri = json.loads(cikti.stdout)
    akis = {s["codec_type"]: s for s in veri["streams"]}
    if "video" not in akis:
        return ekle("HATA", "Görüntü akışı yok")
    v, sure = akis["video"], float(veri["format"]["duration"])
    w, h = v["width"], v["height"]
    if abs(w / h - 9 / 16) > 0.01:
        ekle("HATA", f"Oran 9:16 değil ({w}x{h})")
    else:
        ekle("TAMAM" if w >= 1080 else "UYARI", f"Boyut {w}x{h}")
    ekle("TAMAM" if v["codec_name"] == "h264" else "UYARI", f"Görüntü kodeği {v['codec_name']}")
    ekle("TAMAM" if "audio" in akis else "UYARI", "Ses var" if "audio" in akis else "Ses akışı yok")
    ekle("TAMAM" if 15 <= sure <= 45 else "UYARI", f"Süre {sure:.1f} sn (hedef 20-35)")

    if kare:
        kare.mkdir(parents=True, exist_ok=True)
        k = "color=red@0.35:t=fill"
        filtre = (f"scale=1080:1920,format=gbrp,drawbox=0:0:1080:240:{k},drawbox=0:1260:1080:660:{k},"
                  f"drawbox=0:240:120:1020:{k},drawbox=960:240:120:600:{k},"
                  f"drawbox=780:840:300:420:{k},scale=360:-2")
        for i, oran in enumerate((0.03, 0.25, 0.5, 0.82, 0.95), 1):
            hedef = kare / f"kare-{i}.png"
            p = subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{sure * oran:.2f}", "-i", str(yol),
                                "-frames:v", "1", "-vf", filtre, str(hedef)],
                               capture_output=True, text=True, encoding="utf-8")
            if p.returncode or not hedef.exists():
                return ekle("HATA", f"Kare üretilemedi: {p.stderr.strip()}")
        ekle("TAMAM", f"5 kare yazıldı, gözle kontrol et: {kare}")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser()
    a.add_argument("--metin", type=Path)
    a.add_argument("--marka", type=Path)
    a.add_argument("--video", type=Path)
    a.add_argument("--kare", type=Path)
    o = a.parse_args()
    if not (o.metin or o.video):
        a.error("--metin veya --video gerekli")
    if o.metin:
        marka = json.loads(o.marka.read_text(encoding="utf-8-sig")) if o.marka else {}
        metin_denetle(o.metin, marka.get("yasak_ifadeler", []))
    if o.video:
        video_denetle(o.video, o.kare)
    sys.exit("HATA" in sonuc)


if __name__ == "__main__":
    main()
