#!/usr/bin/env python3
"""Cover Reel Otomatis — frame terbaik video + teks besar jadi cover 9:16.

Mengambil beberapa frame kandidat dari video, memilih yang paling detail,
lalu menempel judul besar di atasnya. Hasil JPG 1080x1920.

Contoh:
  cover_reel.py <url-atau-berkas> --judul "IKAN INI MENEMBAK DARI AIR!" --out cover.jpg
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile
import textwrap

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]


def run(cmd):
    print("+", " ".join(str(c) for c in cmd), flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.stderr.write(r.stderr[-3000:])
        raise SystemExit(f"Perintah gagal (exit {r.returncode}): {cmd[0]}")
    return r.stdout


def download(url, work_dir):
    try:
        import yt_dlp  # noqa: F401
    except ImportError:
        raise SystemExit("yt-dlp belum terpasang. Pasang dulu: pip install yt-dlp")
    out_tpl = os.path.join(work_dir, "source.%(ext)s")
    run([sys.executable, "-m", "yt_dlp", "--no-playlist",
         "-f", "bv*[height<=1080]+ba/b[height<=1080]/b",
         "--merge-output-format", "mp4", "-o", out_tpl, url])
    for name in sorted(os.listdir(work_dir)):
        if name.startswith("source."):
            return os.path.join(work_dir, name)
    raise SystemExit("Unduhan selesai tetapi berkas sumber tidak ditemukan.")


def probe_duration(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
               "-of", "json", path])
    return float(json.loads(out)["format"]["duration"])


def find_font():
    for f in FONT_CANDIDATES:
        if os.path.exists(f):
            return f
    return None


def main():
    ap = argparse.ArgumentParser(description="Cover Reel Otomatis")
    ap.add_argument("input", help="Tautan video online atau berkas video lokal")
    ap.add_argument("--judul", required=True, help="Teks besar di cover")
    ap.add_argument("--out", default="cover.jpg")
    ap.add_argument("--kandidat", type=int, default=8,
                    help="Jumlah frame kandidat yang dinilai (bawaan 8)")
    args = ap.parse_args()

    font = find_font()
    if not font:
        raise SystemExit("Font bold tidak ditemukan di sistem.")
    judul = "\n".join(textwrap.wrap(args.judul.upper(), width=16))

    with tempfile.TemporaryDirectory() as tmp:
        if args.input.startswith(("http://", "https://")):
            src = download(args.input, tmp)
        else:
            src = os.path.abspath(args.input)
            if not os.path.exists(src):
                raise SystemExit(f"Berkas tidak ditemukan: {src}")
        total = probe_duration(src)
        # Kandidat tersebar merata, hindari 5% pertama dan terakhir
        best, best_size = None, -1
        for i in range(args.kandidat):
            t = total * (0.05 + 0.9 * (i + 0.5) / args.kandidat)
            frame = os.path.join(tmp, f"kandidat-{i}.jpg")
            run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", src,
                 "-frames:v", "1", "-q:v", "2", frame])
            # Berkas JPEG terbesar ≈ frame paling detail/tajam
            size = os.path.getsize(frame)
            if size > best_size:
                best, best_size = frame, size
        judul_file = os.path.join(tmp, "judul.txt")
        with open(judul_file, "w", encoding="utf-8") as f:
            f.write(judul)
        vf = ("split[a][b];"
              "[a]scale=1080:1920:force_original_aspect_ratio=increase,"
              "crop=1080:1920,boxblur=40:2[bg];"
              "[b]scale=1080:-2[fg];"
              "[bg][fg]overlay=(W-w)/2:(H-h)/2,"
              f"drawtext=fontfile={font}:textfile={judul_file}"
              ":fontsize=84:fontcolor=white:borderw=6:bordercolor=black"
              ":line_spacing=12:x=(w-text_w)/2:y=140")
        run(["ffmpeg", "-y", "-v", "error", "-i", best, "-vf", vf,
             "-frames:v", "1", "-q:v", "2", os.path.abspath(args.out)])
    print(f"Selesai: {args.out} (1080x1920, judul: {args.judul!r})")


if __name__ == "__main__":
    main()
