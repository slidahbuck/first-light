"""
update_rss.py — Update the podcast RSS feed with today's audio.

Generates a valid podcast RSS 2.0 feed compatible with Apple Podcasts,
Overcast, Pocket Casts, and other podcast apps.

The feed XML is written to the Astro public directory for deployment.

Phase 3: Implements full podcast feed generation and R2 upload.
"""

import xml.etree.ElementTree as ET
from datetime import date, datetime
from pathlib import Path
from email.utils import format_datetime

AUDIO_DIR = Path(__file__).parent.parent / "audio"
FEED_PATH = Path(__file__).parent.parent / "astro" / "public" / "feed.xml"
SITE_URL = "https://firstlightdaily.com"


def main():
    today = date.today().isoformat()
    audio_path = AUDIO_DIR / f"{today}.mp3"

    if not audio_path.exists():
        print(f"No audio file for {today}. Skipping RSS update.")
        return

    # Phase 3: implement full RSS feed generation
    # - Read existing feed.xml if it exists
    # - Add new episode entry
    # - Upload audio to R2
    # - Write updated feed
    print(f"[stub] Would update podcast RSS feed for {today}")
    print(f"[stub] Audio file: {audio_path}")
    print(f"[stub] Feed path: {FEED_PATH}")


if __name__ == "__main__":
    main()
