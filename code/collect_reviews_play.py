#!/usr/bin/env python3
"""
Ambil ulasan Google Play untuk memperpanjang data naskah MyPertamina (target GIQ).

Jalankan di komputer Anda sendiri:
    pip install google-play-scraper pandas
    python ambil_ulasan_play.py --app mypertamina --mulai 2022-01-01
    python ambil_ulasan_play.py --app jmo --mulai 2022-01-01

Cara kerja: mengambil ulasan dari yang terbaru ke belakang (Sort.NEWEST), 200 per
permintaan, dan berhenti saat tanggal ulasan sudah lebih tua dari --mulai.
Setiap halaman langsung ditulis ke CSV (aman bila terputus; jalankan ulang lalu
duplikat dibuang lewat reviewId).

Catatan:
- Pastikan ID paket benar: buka https://play.google.com/store/apps/details?id=<ID>
- Google bisa membatasi kedalaman riwayat. Log "terlama" menunjukkan sampai
  tanggal berapa riwayat terjangkau. Bila berhenti sebelum --mulai, laporkan
  angkanya; desain penelitian akan disesuaikan.
- Gunakan untuk keperluan riset dan patuhi ketentuan layanan Google Play.
"""
import argparse, csv, os, sys, time
from datetime import datetime
from google_play_scraper import reviews, Sort

APPS = {
    # kunci: ID paket Google Play (verifikasi sebelum dipakai)
    "mypertamina": "com.dafturn.mypertamina",
    "jmo": "com.bpjstku",                 # JMO (dulu BPJSTKU), kontrol
    "satusehat": "com.telkom.tracencare",  # PeduliLindungi -> SATUSEHAT Mobile
    "mobilejkn": "app.bpjs.mobile",        # Mobile JKN, kontrol
}

ap = argparse.ArgumentParser()
ap.add_argument("--app", required=True, help="kunci di APPS atau ID paket langsung")
ap.add_argument("--mulai", required=True, help="tanggal terlama yang dibutuhkan, YYYY-MM-DD")
ap.add_argument("--keluar", default=None, help="nama file CSV keluaran")
ap.add_argument("--jeda", type=float, default=1.0, help="detik antarpermintaan")
a = ap.parse_args()

app_id = APPS.get(a.app, a.app)
batas = datetime.strptime(a.mulai, "%Y-%m-%d")
out = a.keluar or f"ulasan_{a.app}_{datetime.now():%Y%m%d}.csv"
kolom = ["reviewId", "at", "score", "content", "thumbsUpCount",
         "reviewCreatedVersion", "replyContent", "repliedAt"]

baru = not os.path.exists(out)
f = open(out, "a", newline="", encoding="utf-8")
w = csv.DictWriter(f, fieldnames=kolom, extrasaction="ignore")
if baru:
    w.writeheader()

token, total, halaman, gagal = None, 0, 0, 0
while True:
    try:
        r, token = reviews(app_id, lang="id", country="id", sort=Sort.NEWEST,
                           count=200, continuation_token=token)
        gagal = 0
    except Exception as e:  # jaringan/pembatasan sementara
        gagal += 1
        if gagal > 5:
            print("Berhenti: gagal 5 kali berturut-turut:", e); break
        time.sleep(30 * gagal); continue
    if not r:
        print("Tidak ada ulasan lagi dari server."); break
    for x in r:
        w.writerow(x)
    f.flush()
    total += len(r); halaman += 1
    terlama = min(x["at"] for x in r)
    if halaman % 25 == 0:
        print(f"{total:,} ulasan | terlama {terlama:%Y-%m-%d}", flush=True)
    if terlama < batas:
        print(f"Selesai: mencapai {terlama:%Y-%m-%d} (< {a.mulai})."); break
    if token is None:
        print("Token habis sebelum mencapai tanggal mulai."); break
    time.sleep(a.jeda)

f.close()
print(f"Total {total:,} ulasan ditulis ke {out}. Terlama: {terlama:%Y-%m-%d}")
