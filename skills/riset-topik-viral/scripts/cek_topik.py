#!/usr/bin/env python3
"""Cek dobel topik terhadap arsip topik yang sudah pernah dibuat.

Contoh:
  cek_topik.py topik-arsip.txt "capung" "hiu greenland" "kura-kura"
Keluar: tiap kandidat ditandai BARU atau PERNAH (+ baris arsip yang mirip).
"""
import re
import sys
import unicodedata


def normalize(text):
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9 ]", " ", text.lower()).split()


def main():
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    archive_path, candidates = sys.argv[1], sys.argv[2:]
    try:
        with open(archive_path, encoding="utf-8") as f:
            archive = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        archive = []
        print(f"(arsip {archive_path} belum ada — semua kandidat dianggap baru)")

    archive_words = [(line, set(normalize(line))) for line in archive]
    for cand in candidates:
        words = set(normalize(cand))
        hits = [line for line, aw in archive_words
                if words and (words <= aw or aw <= words
                              or len(words & aw) >= max(1, len(words) - 1))]
        if hits:
            print(f"PERNAH : {cand}  (mirip arsip: {'; '.join(hits)})")
        else:
            print(f"BARU   : {cand}")


if __name__ == "__main__":
    main()
