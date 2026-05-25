"""
generate_audio.py — Generate MP3 audio from the daily script using Kokoro TTS.

Reads the audio script for today, runs it through Kokoro TTS (local ONNX model),
and outputs an MP3 file.

Voice options:
- af_sky: Female, clear, news-adjacent (default)
- am_michael: Male, measured

Fallback: macOS `say` command if Kokoro is unavailable.

Requires:
- pip install kokoro-onnx soundfile
- Kokoro ONNX model weights (~300 MB)
- ffmpeg (for format conversion if needed)
"""

import subprocess
import sys
from datetime import date
from pathlib import Path

SCRIPTS_DIR = Path(__file__).parent.parent / "audio-scripts"
AUDIO_DIR = Path(__file__).parent.parent / "audio"

VOICE = "af_sky"
SPEED = 1.0
LANG = "en-us"


def generate_with_kokoro(script_text: str, output_path: Path) -> bool:
    """Generate audio using Kokoro TTS. Returns True on success."""
    try:
        from kokoro_onnx import Kokoro
        import soundfile as sf

        model_path = Path.home() / ".kokoro" / "kokoro-v0_19.onnx"
        voices_path = Path.home() / ".kokoro" / "voices.bin"

        if not model_path.exists():
            print(f"Kokoro model not found at {model_path}")
            return False

        kokoro = Kokoro(str(model_path), str(voices_path))
        samples, sample_rate = kokoro.create(
            script_text,
            voice=VOICE,
            speed=SPEED,
            lang=LANG,
        )

        # Write as WAV first, then convert to MP3
        wav_path = output_path.with_suffix(".wav")
        sf.write(str(wav_path), samples, sample_rate)

        # Convert to MP3 with ffmpeg
        subprocess.run(
            ["ffmpeg", "-y", "-i", str(wav_path), "-b:a", "128k", str(output_path)],
            check=True,
            capture_output=True,
        )
        wav_path.unlink()
        return True

    except ImportError:
        print("Kokoro TTS not installed. Run: pip install kokoro-onnx soundfile")
        return False
    except Exception as e:
        print(f"Kokoro TTS failed: {e}")
        return False


def generate_with_say(script_text: str, output_path: Path) -> bool:
    """Fallback: generate audio using macOS say command."""
    try:
        aiff_path = output_path.with_suffix(".aiff")
        subprocess.run(
            ["say", "-o", str(aiff_path), script_text[:5000]],  # say has limits
            check=True,
        )
        subprocess.run(
            ["ffmpeg", "-y", "-i", str(aiff_path), "-b:a", "128k", str(output_path)],
            check=True,
            capture_output=True,
        )
        aiff_path.unlink()
        return True
    except Exception as e:
        print(f"macOS say fallback also failed: {e}")
        return False


def main():
    today = date.today().isoformat()
    script_path = SCRIPTS_DIR / f"{today}-script.md"

    if not script_path.exists():
        print(f"No audio script found for {today}. Run generate_audio_script.py first.")
        return

    script_text = script_path.read_text()
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    output_path = AUDIO_DIR / f"{today}.mp3"

    print(f"Generating audio for {today} ({len(script_text.split())} words)...")

    if generate_with_kokoro(script_text, output_path):
        print(f"Audio generated: {output_path}")
    elif generate_with_say(script_text, output_path):
        print(f"Audio generated (fallback): {output_path}")
    else:
        print("Audio generation failed. No TTS available.")
        sys.exit(1)


if __name__ == "__main__":
    main()
