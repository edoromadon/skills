#!/usr/bin/env python3
"""Hitung skor potensi viral (%) untuk kandidat klip Auto Clipper.

Usage: viral_score.py <kandidat.json>

kandidat.json: daftar kandidat, tiap kandidat berisi "title" dan nilai
0-10 untuk tujuh komponen:
  hook       kekuatan 3 detik pertama (maks berbobot 25)
  emosi      lucu/haru/marah/takjub/kontroversial (20)
  mandiri    bisa dipahami tanpa konteks video penuh (15)
  cerita     awal-tengah-akhir utuh, ada payoff (15)
  shareable  kutipan yang memancing komentar/share (10)
  durasi     20-60 detik, ritme rapat tanpa jeda mati (10)
  kejelasan  audio dan teks transkrip jelas (5)

Skor akhir = jumlah (nilai/10 x bobot), dibulatkan, skala 0-100%.
Hasil dicetak sebagai JSON terurut dari skor tertinggi, lengkap dengan
rincian poin per komponen dan label potensi. Skor ini estimasi untuk
membandingkan kandidat dalam satu video, bukan jaminan viral.
"""
import json
import sys

WEIGHTS = {
    "hook": 25,
    "emosi": 20,
    "mandiri": 15,
    "cerita": 15,
    "shareable": 10,
    "durasi": 10,
    "kejelasan": 5,
}


def label(score):
    if score >= 85:
        return "sangat tinggi"
    if score >= 70:
        return "tinggi"
    if score >= 55:
        return "sedang"
    return "rendah"


def score_candidate(cand):
    title = cand.get("title", "(tanpa judul)")
    breakdown = {}
    total = 0.0
    for key, weight in WEIGHTS.items():
        if key not in cand:
            raise ValueError(f"kandidat '{title}': komponen '{key}' belum dinilai")
        value = float(cand[key])
        if not 0 <= value <= 10:
            raise ValueError(
                f"kandidat '{title}': nilai '{key}' harus 0-10, dapat {value}")
        points = value / 10 * weight
        breakdown[key] = round(points, 1)
        total += points
    score = int(round(total))
    return {
        "title": title,
        "skor_viral_persen": score,
        "label": label(score),
        "rincian_poin": breakdown,
    }


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    with open(sys.argv[1]) as f:
        candidates = json.load(f)
    if isinstance(candidates, dict):
        candidates = [candidates]
    results = [score_candidate(c) for c in candidates]
    results.sort(key=lambda r: r["skor_viral_persen"], reverse=True)
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
