# lahoza.com

Personal blog. Hugo + PaperMod, hosted on Cloudflare Pages, comments via Giscus.

## Local development

```bash
brew install hugo                 # needs Hugo >= 0.158
git submodule update --init       # fetch the theme
hugo server -D                    # http://localhost:1313 (includes drafts)
```

## New post

```bash
hugo new content posts/my-post.md   # set draft: false when ready, then push
```

## Cloudflare Pages build settings

- Framework preset: Hugo
- Build command: `hugo --gc --minify`
- Output directory: `public`
- Environment variable: `HUGO_VERSION` = `0.158.0` (or newer)

## Audio version of a post

Posts are folders (`content/posts/<slug>/index.md`). Put an `audio.mp3` next to `index.md`
and a player appears at the top of the post. `scripts/tts.py` makes it in your cloned voice,
locally and for free (Qwen3-TTS on Apple Silicon via mlx-audio).

One-time setup:

```bash
brew install ffmpeg
python3 -m venv ~/.venvs/tts
~/.venvs/tts/bin/pip install -U mlx-audio numpy
mkdir -p ~/voice   # keep your voice sample OUT of this public repo
# record 10-30 s of yourself reading (QuickTime → New Audio Recording), then:
ffmpeg -i ~/Desktop/reference.m4a -ac 1 -ar 24000 ~/voice/reference.wav
# and write exactly what you said into ~/voice/reference.txt
```

Each post:

```bash
~/.venvs/tts/bin/python scripts/tts.py content/posts/<slug> --dry-run   # check the text
~/.venvs/tts/bin/python scripts/tts.py content/posts/<slug>             # writes audio.mp3
```

Regenerate after edits with `--force`. Add `--elevenlabs` to use ElevenLabs instead
(needs `ELEVENLABS_API_KEY` and `ELEVENLABS_VOICE_ID`).
Cloudflare Pages limits files to 25 MB (~35 min at the script's 96 kbps).
