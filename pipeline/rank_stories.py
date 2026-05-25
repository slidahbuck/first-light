"""
rank_stories.py — Score and rank stories using v3.2 editorial rules.

Reads raw_stories.json from pull_sources, applies scoring based on:
- Source tier (Tier 1 > Tier 2 > Tier 3)
- Recency (last 24 hours preferred)
- Topic relevance to user's interest areas
- Story freshness (Day 1 stories score higher than Day 3+)

Outputs ranked_stories.json with stories assigned to modules.

Phase 2: Implements actual scoring and module assignment.
"""

import json
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"


def load_editorial_config() -> dict:
    """Load editorial scoring weights and topic priorities."""
    config_path = Path(__file__).parent.parent / "config" / "editorial.yaml"
    import yaml
    with open(config_path) as f:
        return yaml.safe_load(f)


def score_story(story: dict, config: dict) -> float:
    """Score a single story based on editorial rules. Returns 0.0-1.0."""
    score = 0.5  # baseline

    # Tier scoring
    tier = story.get("tier", 3)
    score += {1: 0.3, 2: 0.15, 3: 0.0}.get(tier, 0)

    # Recency bonus
    # Phase 2: implement datetime comparison

    # Topic relevance
    # Phase 2: match against editorial.yaml priorities

    return min(score, 1.0)


def assign_modules(ranked: list[dict], config: dict) -> dict:
    """
    Assign stories to modules following v3.2 rules:
    - WYNTKT: top 5 stories overall
    - Hawaii: top 3-5 Hawaii-tagged stories
    - AI: top 1-3 AI-tagged stories
    - Running Stories: Day 3+ stories (compressed)
    - Watchlist: stories with 2+ no-update days
    - One Big Idea: best AI-focused long-form candidate
    - Conversation Starters: 2 best discussion-worthy items
    """
    modules = {
        "wyntkt": [],
        "hawaii": [],
        "ai": [],
        "running_stories": [],
        "watchlist": [],
        "one_big_idea": None,
        "conversation_starters": [],
    }
    # Phase 2: implement module assignment logic
    return modules


def main():
    raw_path = DATA_DIR / "raw_stories.json"
    if not raw_path.exists():
        print("No raw_stories.json found. Run pull_sources.py first.")
        return

    with open(raw_path) as f:
        stories = json.load(f)

    config = load_editorial_config()

    # Score and sort
    for story in stories:
        story["score"] = score_story(story, config)
    ranked = sorted(stories, key=lambda s: s["score"], reverse=True)

    # Assign to modules
    modules = assign_modules(ranked, config)

    output_path = DATA_DIR / "ranked_stories.json"
    with open(output_path, "w") as f:
        json.dump({"ranked": ranked, "modules": modules}, f, indent=2)

    print(f"Ranked {len(ranked)} stories, assigned to modules")


if __name__ == "__main__":
    main()
