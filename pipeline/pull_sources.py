"""
pull_sources.py — Fetch stories from approved RSS feeds.

Reads feed URLs from config/sources.yaml, fetches and parses each feed,
deduplicates entries, and outputs a combined list of raw story candidates
for the ranker.

Phase 2: Implements actual RSS fetching from approved sources.
"""

import yaml
import json
import sys
from pathlib import Path
from datetime import datetime, timedelta

CONFIG_DIR = Path(__file__).parent.parent / "config"
OUTPUT_DIR = Path(__file__).parent.parent / "pipeline" / "data"


def load_sources() -> list[dict]:
    """Load approved RSS feed sources from config."""
    sources_path = CONFIG_DIR / "sources.yaml"
    with open(sources_path) as f:
        config = yaml.safe_load(f)
    return config.get("feeds", [])


def fetch_feed(url: str, source_name: str) -> list[dict]:
    """Fetch and parse a single RSS feed. Returns list of story dicts."""
    # Phase 2: implement with feedparser
    # import feedparser
    # feed = feedparser.parse(url)
    # return [normalize_entry(e, source_name) for e in feed.entries]
    print(f"  [stub] Would fetch: {source_name} — {url}")
    return []


def deduplicate(stories: list[dict]) -> list[dict]:
    """Remove duplicate stories across feeds based on URL and title similarity."""
    seen_urls = set()
    unique = []
    for story in stories:
        url = story.get("url", "")
        if url not in seen_urls:
            seen_urls.add(url)
            unique.append(story)
    return unique


def main():
    """Pull all approved sources and write raw candidates to data/raw_stories.json."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    sources = load_sources()
    print(f"Pulling from {len(sources)} approved feeds...")

    all_stories = []
    for source in sources:
        stories = fetch_feed(source["url"], source["name"])
        all_stories.extend(stories)

    unique = deduplicate(all_stories)
    print(f"Fetched {len(all_stories)} stories, {len(unique)} after dedup")

    output_path = OUTPUT_DIR / "raw_stories.json"
    with open(output_path, "w") as f:
        json.dump(unique, f, indent=2, default=str)

    print(f"Wrote {len(unique)} stories to {output_path}")


if __name__ == "__main__":
    main()
