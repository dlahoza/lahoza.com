#!/usr/bin/env python3
"""Generate audio.mp3 for a post, read in your cloned voice.

Usage:
  python3 scripts/tts.py content/posts/<post-folder>             # generate audio.mp3 (local, free)
  python3 scripts/tts.py content/posts/<post-folder> --dry-run   # only print the text that will be read
  python3 scripts/tts.py content/posts/<post-folder> --force     # regenerate even if audio.mp3 exists
  python3 scripts/tts.py content/posts/<post-folder> --elevenlabs  # use ElevenLabs instead

Local engine (default): Qwen3-TTS via mlx-audio on Apple Silicon. Needs ffmpeg and:
  TTS_REF_AUDIO   path to a 10-30 s WAV of you reading   (default ~/voice/reference.wav)
  TTS_REF_TEXT    path to a .txt with exactly what you say in it (default ~/voice/reference.txt)
  TTS_MODEL       default mlx-community/Qwen3-TTS-12Hz-1.7B-Base-8bit

ElevenLabs engine: ELEVENLABS_API_KEY, ELEVENLABS_VOICE_ID, optional ELEVENLABS_MODEL (default eleven_v4).
"""
import json, os, re, subprocess, sys, tempfile, urllib.error, urllib.request, wave
from pathlib import Path


# ---------- Markdown -> plain text ----------

def markdown_to_speech_text(md: str) -> str:
    title = ""
    if md.startswith("---"):
        _, fm, md = md.split("---", 2)
        m = re.search(r'^title:\s*["\']?(.*?)["\']?\s*$', fm, re.M)
        if m:
            title = m.group(1)
    md = re.sub(r"```.*?```", "", md, flags=re.S)                 # code blocks
    md = re.sub(r"\{\{[<%].*?[%>]\}\}", "", md, flags=re.S)       # Hugo shortcodes
    md = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", md)              # images -> alt text
    md = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", md)               # links -> text
    md = re.sub(r"<[^>]+>", "", md)                                # HTML tags
    md = re.sub(r"^#{1,6}\s*(.+)$", r"\1.", md, flags=re.M)        # headings -> sentence
    md = re.sub(r"(\*\*|__|\*|_|`)", "", md)                       # emphasis, inline code
    md = re.sub(r"^\s*[-*+]\s+", "", md, flags=re.M)               # bullets
    md = re.sub(r"\.\.$", ".", md, flags=re.M)
    paras = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", md)]
    paras = [p for p in paras if p]
    if title:
        paras.insert(0, title + ".")
    return "\n\n".join(paras)


def split_sentences(para: str, limit: int):
    """Split a paragraph into pieces of at most ~limit chars, on sentence boundaries."""
    sents = re.split(r'(?<=[.!?…"”])\s+(?=[A-Z0-9"“(])', para)
    cur = ""
    for s in sents:
        if cur and len(cur) + len(s) + 1 > limit:
            yield cur
            cur = s
        else:
            cur = f"{cur} {s}" if cur else s
    if cur:
        yield cur


# ---------- Local engine: Qwen3-TTS on MLX ----------

def generate_local(text: str, out: Path):
    try:
        import numpy as np
        from mlx_audio.tts.utils import load_model
    except ImportError:
        sys.exit("mlx-audio is not installed. See README → 'Audio version of a post'.")
    ref_audio = Path(os.path.expanduser(os.environ.get("TTS_REF_AUDIO", "~/voice/reference.wav")))
    ref_text_file = Path(os.path.expanduser(os.environ.get("TTS_REF_TEXT", "~/voice/reference.txt")))
    for f in (ref_audio, ref_text_file):
        if not f.exists():
            sys.exit(f"Missing {f}. See README → 'Audio version of a post'.")
    ref_text = ref_text_file.read_text(encoding="utf-8").strip()
    model_id = os.environ.get("TTS_MODEL", "mlx-community/Qwen3-TTS-12Hz-1.7B-Base-8bit")

    print(f"Loading {model_id} (first run downloads it)...")
    model = load_model(model_id)

    paras = text.split("\n\n")
    total = sum(len(list(split_sentences(p, 400))) for p in paras)
    pieces, sr, n = [], None, 0
    for pi, para in enumerate(paras):
        for chunk in split_sentences(para, 400):
            n += 1
            print(f"  [{n}/{total}] {chunk[:70]}...")
            audio = []
            for r in model.generate(text=chunk, ref_audio=str(ref_audio), ref_text=ref_text):
                audio.append(np.array(r.audio, dtype=np.float32).reshape(-1))
                sr = sr or getattr(r, "sample_rate", None) or getattr(model, "sample_rate", 24000)
            pieces.append(np.concatenate(audio))
            pieces.append(np.zeros(int(sr * 0.25), dtype=np.float32))   # short pause between sentences
        pieces.append(np.zeros(int(sr * 0.45), dtype=np.float32))       # longer pause between paragraphs

    pcm = np.clip(np.concatenate(pieces), -1, 1)
    with tempfile.TemporaryDirectory() as tmp:
        wav_path = Path(tmp) / "audio.wav"
        with wave.open(str(wav_path), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(int(sr))
            w.writeframes((pcm * 32767).astype("<i2").tobytes())
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav_path),
                        "-ac", "1", "-b:a", "96k", str(out)], check=True)


# ---------- ElevenLabs engine ----------

def generate_elevenlabs(text: str, out: Path):
    key = os.environ.get("ELEVENLABS_API_KEY") or sys.exit("Set ELEVENLABS_API_KEY")
    voice = os.environ.get("ELEVENLABS_VOICE_ID") or sys.exit("Set ELEVENLABS_VOICE_ID")
    model = os.environ.get("ELEVENLABS_MODEL", "eleven_v4")
    chunks, cur = [], ""
    for p in text.split("\n\n"):
        if cur and len(cur) + len(p) + 2 > 9000:
            chunks.append(cur); cur = p
        else:
            cur = f"{cur}\n\n{p}" if cur else p
    if cur:
        chunks.append(cur)
    parts, ids = [], []
    for i, piece in enumerate(chunks, 1):
        print(f"Generating part {i}/{len(chunks)} ({len(piece)} chars)...")
        body = {"text": piece, "model_id": model}
        if ids:
            body["previous_request_ids"] = ids[-3:]
        req = urllib.request.Request(
            f"https://api.elevenlabs.io/v1/text-to-speech/{voice}?output_format=mp3_44100_128",
            data=json.dumps(body).encode(), method="POST",
            headers={"xi-api-key": key, "Content-Type": "application/json", "Accept": "audio/mpeg"})
        try:
            with urllib.request.urlopen(req, timeout=600) as r:
                parts.append(r.read())
                if r.headers.get("request-id"):
                    ids.append(r.headers["request-id"])
        except urllib.error.HTTPError as e:
            sys.exit(f"ElevenLabs error {e.code}: {e.read().decode(errors='replace')}")
    out.write_bytes(b"".join(parts))


# ---------- main ----------

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = {a for a in sys.argv[1:] if a.startswith("--")}
    if len(args) != 1:
        sys.exit(__doc__)
    folder = Path(args[0])
    md_file = folder / "index.md"
    if not md_file.exists():
        sys.exit(f"{md_file} not found (posts with audio need to be a folder with index.md)")
    text = markdown_to_speech_text(md_file.read_text(encoding="utf-8"))

    if "--dry-run" in flags:
        print(text)
        print(f"\n[{len(text)} characters]")
        return
    out = folder / "audio.mp3"
    if out.exists() and "--force" not in flags:
        sys.exit(f"{out} already exists; use --force to regenerate")

    (generate_elevenlabs if "--elevenlabs" in flags else generate_local)(text, out)
    print(f"Saved {out} ({out.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
