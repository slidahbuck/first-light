"""
generate_audio_script.py — Transform written content into a spoken audio script.

Reads today's content Markdown and produces an audio script with these
transformations (per editorial spec):

DROP:
- Source-tier labels
- URLs and link references
- "Source:" metadata lines (weave attribution into prose instead)
- Source notes, caveat parentheticals
- Bullet lists (rephrase as flowing prose)
- "Tags:" lines

ADD:
- Module transitions ("Now to today's Hawaii section...")
- Brief intro: "Good morning. It's [day, date]. Today on First Light..."
- Brief outro: "That's First Light for [date]. Listen again tomorrow."
- Pacing pauses (commas/periods for natural TTS breathing)

REPHRASE:
- Bullets → spoken sentences
- Numbered lists → ordinal speech ("First... Second... Third...")
- Conversation Starters: read audience tag as context, then opener naturally

Length target: ~2,200-2,700 words (15-18 min at 150 wpm)

Phase 2: Implements actual transformation via Claude API.
"""

import re
from datetime import date
from pathlib import Path

CONTENT_DIR = Path(__file__).parent.parent / "content"
SCRIPTS_DIR = Path(__file__).parent.parent / "audio-scripts"


def transform_to_audio_script(content_md: str, today_display: str) -> str:
    """Transform written Markdown content into a spoken audio script."""
    # Phase 2: implement full transformation
    # For now, create a minimal script structure

    intro = (
        f"Good morning. It's {today_display}. Today on First Light, "
        f"here's what you need to know."
    )

    outro = (
        f"\n\nThat's First Light for {today_display}. "
        f"Listen again tomorrow."
    )

    # Stub: strip markdown formatting as a starting point
    script = content_md
    script = re.sub(r"^#{1,3}\s+", "", script, flags=re.MULTILINE)
    script = re.sub(r"\*\*([^*]+)\*\*", r"\1", script)
    script = re.sub(r"^- .+$", "", script, flags=re.MULTILINE)
    script = re.sub(r"---", "", script)
    script = re.sub(r"\n{3,}", "\n\n", script)

    return f"{intro}\n\n{script.strip()}\n{outro}"


def main():
    today = date.today().isoformat()
    today_display = date.today().strftime("%A, %B %d, %Y")

    content_path = CONTENT_DIR / f"{today}.md"
    if not content_path.exists():
        print(f"No content file found for {today}")
        return

    content = content_path.read_text()
    script = transform_to_audio_script(content, today_display)

    SCRIPTS_DIR.mkdir(parents=True, exist_ok=True)
    output_path = SCRIPTS_DIR / f"{today}-script.md"
    output_path.write_text(script)
    print(f"Wrote audio script to {output_path} ({len(script.split())} words)")


if __name__ == "__main__":
    main()
