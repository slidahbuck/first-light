"""
run_daily.py — Orchestrate the full daily build pipeline.

Scheduled to run at 4:30 AM HST via launchd.
Target completion: by 5:30 AM HST.

Pipeline steps:
1. Pull sources (RSS feeds)
2. Rank stories (v3.2 scoring)
3. Draft cards (generate Markdown content)
4. Generate audio script (transform for spoken delivery)
5. Generate audio (Kokoro TTS)
6. Build and deploy site (Astro + Cloudflare Pages)
7. Update podcast RSS feed
8. Send notifications (email + text)
"""

import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

PIPELINE_DIR = Path(__file__).parent
STEPS = [
    ("pull_sources.py", "Pulling sources"),
    ("rank_stories.py", "Ranking stories"),
    ("draft_cards.py", "Drafting cards"),
    ("generate_audio_script.py", "Generating audio script"),
    ("generate_audio.py", "Generating audio"),
    ("deploy.py", "Building and deploying site"),
    ("update_rss.py", "Updating podcast feed"),
    ("notify.py", "Sending notifications"),
]


def run_step(script: str, description: str) -> bool:
    """Run a single pipeline step. Returns True on success."""
    print(f"\n{'='*60}")
    print(f"  {description}...")
    print(f"{'='*60}")

    result = subprocess.run(
        [sys.executable, str(PIPELINE_DIR / script)],
        capture_output=True,
        text=True,
    )

    if result.stdout:
        print(result.stdout)
    if result.returncode != 0:
        print(f"FAILED: {script}")
        if result.stderr:
            print(result.stderr)
        return False
    return True


def main():
    start = time.time()
    print(f"First Light daily build starting at {datetime.now().strftime('%H:%M:%S')}")
    print(f"Date: {datetime.now().strftime('%A, %B %d, %Y')}")

    failed = []
    for script, description in STEPS:
        if not run_step(script, description):
            failed.append(script)
            # Continue on failure for non-critical steps
            if script in ("pull_sources.py", "draft_cards.py"):
                print(f"CRITICAL FAILURE: {script} — aborting pipeline")
                sys.exit(1)

    elapsed = time.time() - start
    print(f"\n{'='*60}")
    print(f"Pipeline complete in {elapsed:.1f}s")
    if failed:
        print(f"Failed steps: {', '.join(failed)}")
    else:
        print("All steps succeeded")
    print(f"{'='*60}")


if __name__ == "__main__":
    main()
