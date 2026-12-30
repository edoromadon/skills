#!/usr/bin/env python3
"""Thumbnail YouTube 1280x720: frame terbaik + teks judul besar."""
import argparse, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 720
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def durasi(path):
    return float(subprocess.check_output(["ffprobe","-v","error","-show_entries",
        "format=duration","-of","csv=p=0",path]).decode().strip())

def kandidat_frame(src, tmp, n=8):
    total = durasi(src); hasil = []
    for i in range(n):
        t = total * (0.05 + 0.9 * i / max(n-1,1))
        f = os.path.join(tmp, f"frame{i}.jpg")
        subprocess.run(["ffmpeg","-y","-v","error","-ss",f"{t:.2f}","-i",src,
            "-frames:v","1","-vf",f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}",f],
            check=True)
        hasil.append(f)
    return hasil

def tempel_judul(img_path, judul, out):
    img = Image.open(img_path).convert("RGB")
    d = ImageDraw.Draw(img)
    kata = judul.upper().split()
    baris, kini = [], ""
    for k in kata:
        if len(kini) + len(k) + 1 <= 14: kini = (kini + " " + k).strip()
        else: baris.append(kini); kini = k
    if kini: baris.append(kini)
    ukuran = 150
    while ukuran > 60:
        font = ImageFont.truetype(FONT, ukuran)
        if all(d.textlength(b, font=font) <= W - 80 for b in baris): break
        ukuran -= 10
    font = ImageFont.truetype(FONT, ukuran)
    tinggi = len(baris) * int(ukuran * 1.15)
    y = H - tinggi - 40
    for b in baris:
        x = (W - d.textlength(b, font=font)) / 2
        d.text((x, y), b, font=font, fill=(255, 235, 0),
               stroke_width=max(4, ukuran//18), stroke_fill=(0,0,0))
        y += int(ukuran * 1.15)
    img.save(out, quality=90)

def main():
    ap = argparse.ArgumentParser(description="Thumbnail YouTube otomatis.")
    ap.add_argument("video"); ap.add_argument("--judul", required=True)
    ap.add_argument("--out", default="thumbnail.jpg")
    ap.add_argument("--kandidat", action="store_true")
    a = ap.parse_args()
    if not os.path.exists(a.video): sys.exit(f"Berkas tidak ditemukan: {a.video}")
    with tempfile.TemporaryDirectory() as tmp:
        frames = kandidat_frame(a.video, tmp)
        frames.sort(key=os.path.getsize, reverse=True)
        if a.kandidat:
            dasar, ext = os.path.splitext(a.out)
            for i, f in enumerate(frames[:4], 1):
                tempel_judul(f, a.judul, f"{dasar}-{i}{ext}")
            print(f"Selesai: 4 kandidat {dasar}-1..4{ext}")
        else:
            tempel_judul(frames[0], a.judul, a.out)
            print(f"Selesai: {a.out} (1280x720, judul: {a.judul!r})")

if __name__ == "__main__":
    main()
