#!/usr/bin/env python3
"""Analisis performa konten dari CSV: jam terbaik, konten terkuat."""
import argparse, csv, re, statistics, sys
from collections import defaultdict

def kolom(fieldnames, *kandidat):
    rendah = {f.lower().strip(): f for f in fieldnames or []}
    for k in kandidat:
        for nama, asli in rendah.items():
            if k in nama: return asli
    return None

def angka(s):
    try: return float(re.sub(r"[^0-9.]", "", str(s).replace(",", "")) or 0)
    except ValueError: return 0.0

def main():
    ap = argparse.ArgumentParser(description="Analisis CSV performa konten.")
    ap.add_argument("csv")
    a = ap.parse_args()
    rows = list(csv.DictReader(open(a.csv, newline="", encoding="utf-8-sig")))
    if not rows: sys.exit("CSV kosong.")
    fn = rows[0].keys()
    k_jam = kolom(fn, "jam", "waktu", "time", "tanggal", "date", "published")
    k_view = kolom(fn, "tayangan", "views", "view", "plays", "impressions")
    k_like = kolom(fn, "suka", "likes", "like", "reactions")
    k_komen = kolom(fn, "komentar", "comments", "comment")
    k_judul = kolom(fn, "judul", "title", "topik", "caption", "name")
    if not k_view: sys.exit(f"Kolom tayangan tidak ditemukan. Kolom ada: {list(fn)}")
    views = [angka(r[k_view]) for r in rows]
    print(f"Konten: {len(rows)} | rata-rata tayangan: {statistics.mean(views):,.0f} | median: {statistics.median(views):,.0f} | tertinggi: {max(views):,.0f}")
    if k_like:
        likes = [angka(r[k_like]) for r in rows]
        print(f"Rata-rata suka: {statistics.mean(likes):,.1f} ({statistics.mean(likes)/max(statistics.mean(views),1)*100:.2f}% dari tayangan)")
    if k_komen:
        komen = [angka(r[k_komen]) for r in rows]
        print(f"Rata-rata komentar: {statistics.mean(komen):,.1f} (rasio komentar {statistics.mean(komen)/max(statistics.mean(views),1)*100:.2f}%)")
    if k_jam:
        per_jam = defaultdict(list)
        for r in rows:
            m = re.search(r"(\d{1,2})[:.]\d{2}", str(r[k_jam]))
            if m: per_jam[int(m.group(1))].append(angka(r[k_view]))
        if per_jam:
            urut = sorted(per_jam.items(), key=lambda kv: statistics.mean(kv[1]), reverse=True)
            print("\nRata-rata tayangan per jam posting:")
            for jam, v in urut:
                print(f"  {jam:02d}:00  n={len(v):<3} rata-rata {statistics.mean(v):,.0f}")
            print(f"Jam terkuat: {urut[0][0]:02d}:00 | terlemah: {urut[-1][0]:02d}:00")
    terbaik = sorted(rows, key=lambda r: angka(r[k_view]), reverse=True)[:3]
    print("\n3 konten terbaik:")
    for r in terbaik:
        print(f"  {angka(r[k_view]):,.0f} tayangan — {r.get(k_judul,'') if k_judul else ''}")
    if len(rows) < 14:
        print("\nCatatan: data <14 konten, kesimpulan masih lemah.")

if __name__ == "__main__":
    main()
