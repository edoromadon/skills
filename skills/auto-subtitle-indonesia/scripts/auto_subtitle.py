#!/usr/bin/env python3
"""Auto Subtitle Indonesia — subtitle kata-per-kata terbakar di video.

Input: tautan video online atau berkas video lokal.
Output: video vertikal 9:16 dengan subtitle Bahasa Indonesia gaya karaoke
(kata yang sedang diucapkan menyala kuning), siap posting.

Contoh:
  auto_subtitle.py <url-atau-berkas> --out hasil.mp4
  auto_subtitle.py video.mp4 --format original
"""
import argparse
import os
import subprocess
import sys
import tempfile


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


def transcribe(audio_path, language):
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        raise SystemExit(
            "faster-whisper belum terpasang. Pasang dulu: pip install faster-whisper")
    model = WhisperModel("small", device="cpu", compute_type="int8")
    segments, _info = model.transcribe(
        audio_path, language=language, word_timestamps=True, vad_filter=True)
    words = []
    for seg in segments:
        for w in seg.words or []:
            text = w.word.strip()
            if text:
                words.append((w.start, w.end, text))
    return words


def ass_time(sec):
    h = int(sec // 3600)
    m = int(sec % 3600 // 60)
    s = sec % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def build_ass(words, path, per_line=4):
    header = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Karaoke,DejaVu Sans,64,&H0000FFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,4,0,2,60,60,420,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = []
    for i in range(0, len(words), per_line):
        chunk = words[i:i + per_line]
        start, end = chunk[0][0], chunk[-1][1]
        text = ""
        for j, (ws, we, wt) in enumerate(chunk):
            dur_cs = max(1, int(round((we - ws) * 100)))
            gap = ""
            if j + 1 < len(chunk):
                gap_cs = int(round((chunk[j + 1][0] - we) * 100))
                if gap_cs > 0:
                    gap = f"{{\\k{gap_cs}}}"
            text += f"{{\\kf{dur_cs}}}{wt} {gap}"
        lines.append(
            f"Dialogue: 0,{ass_time(start)},{ass_time(end)},Karaoke,,0,0,0,,{text.strip()}")
    with open(path, "w", encoding="utf-8") as f:
        f.write(header + "\n".join(lines) + "\n")
    return len(lines)


def main():
    ap = argparse.ArgumentParser(description="Auto Subtitle Indonesia")
    ap.add_argument("input", help="Tautan video online atau berkas video lokal")
    ap.add_argument("--out", default="hasil-subtitle.mp4")
    ap.add_argument("--format", choices=["vertical", "original"], default="vertical")
    ap.add_argument("--language", default="id",
                    help="Kode bahasa ucapan (bawaan: id)")
    args = ap.parse_args()

    with tempfile.TemporaryDirectory() as tmp:
        if args.input.startswith(("http://", "https://")):
            src = download(args.input, tmp)
        else:
            src = os.path.abspath(args.input)
            if not os.path.exists(src):
                raise SystemExit(f"Berkas tidak ditemukan: {src}")
        audio = os.path.join(tmp, "audio.wav")
        run(["ffmpeg", "-y", "-v", "error", "-i", src,
             "-vn", "-ac", "1", "-ar", "16000", audio])
        words = transcribe(audio, args.language)
        if not words:
            raise SystemExit("Tidak ada ucapan terdeteksi di video ini.")
        ass = os.path.join(tmp, "subtitle.ass")
        n_lines = build_ass(words, ass)
        if args.format == "vertical":
            vf = ("split[a][b];"
                  "[a]scale=1080:1920:force_original_aspect_ratio=increase,"
                  "crop=1080:1920,boxblur=40:2[bg];"
                  "[b]scale=1080:-2[fg];"
                  "[bg][fg]overlay=(W-w)/2:(H-h)/2,"
                  f"ass={ass}")
        else:
            vf = f"ass={ass}"
        run(["ffmpeg", "-y", "-v", "error", "-i", src, "-vf", vf,
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
             "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
             os.path.abspath(args.out)])
    print(f"Selesai: {args.out} ({len(words)} kata, {n_lines} baris subtitle)")


if __name__ == "__main__":
    main()
