"""
draft_cards.py — Generate Markdown content for today's daily brief.

Takes ranked_stories.json (with module assignments) and produces the day's
Markdown file in content/YYYY-MM-DD.md following the editorial spec.

Card format (mandatory for all modules):
- Headline (1-2 sentences)
- "Why it matters to you" (TWO sentences: immediate impact + specific leading indicator)
- Source, published date, content type, confidence, tier, source note, tags

Phase 2: Implements Claude API calls for card drafting.
"""

import json
from datetime import date
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"
CONTENT_DIR = Path(__file__).parent.parent / "content"


def format_card(story: dict) -> str:
    """Format a single story into a Markdown card."""
    lines = [
        f"### {story.get('headline', 'Untitled')}",
        "",
        story.get("summary", ""),
        "",
        f"**Why it matters to you:** {story.get('why_it_matters', 'TBD')}",
        "",
    ]

    # Metadata
    meta_fields = [
        ("Source", "source"),
        ("Published", "published"),
        ("Content type", "content_type"),
        ("Confidence", "confidence"),
        ("Tier", "tier"),
        ("Source note", "source_note"),
        ("Tags", "tags"),
    ]
    for label, key in meta_fields:
        val = story.get(key)
        if val:
            if isinstance(val, list):
                val = ", ".join(val)
            lines.append(f"- **{label}:** {val}")

    return "\n".join(lines)


def build_daily_markdown(modules: dict, today: str) -> str:
    """Assemble all modules into a complete daily Markdown file."""
    parts = [f"# First Light — {today}", "", "---", ""]

    section_map = [
        ("wyntkt", "What You Need to Know Today"),
        ("hawaii", "Hawaii"),
        ("ai", "AI"),
        ("running_stories", "Running Stories"),
        ("watchlist", "Watchlist"),
    ]

    for key, title in section_map:
        stories = modules.get(key, [])
        if stories:
            parts.append(f"## {title}")
            parts.append("")
            for story in stories:
                parts.append(format_card(story))
                parts.append("")
                parts.append("---")
                parts.append("")

    # One Big Idea
    big_idea = modules.get("one_big_idea")
    if big_idea:
        parts.append("## One Big Idea")
        parts.append("")
        parts.append(format_card(big_idea))
        parts.append("")
        parts.append("---")
        parts.append("")

    # Conversation Starters
    starters = modules.get("conversation_starters", [])
    if starters:
        parts.append("## Conversation Starters")
        parts.append("")
        for s in starters:
            parts.append(format_card(s))
            parts.append("")
            parts.append("---")
            parts.append("")

    parts.append(f"*End of today's First Light.*")
    return "\n".join(parts)


def main():
    ranked_path = DATA_DIR / "ranked_stories.json"
    if not ranked_path.exists():
        print("No ranked_stories.json found. Run rank_stories.py first.")
        return

    with open(ranked_path) as f:
        data = json.load(f)

    today = date.today().isoformat()
    today_display = date.today().strftime("%A, %B %d, %Y")

    md = build_daily_markdown(data["modules"], today_display)

    output_path = CONTENT_DIR / f"{today}.md"
    output_path.write_text(md)
    print(f"Wrote daily content to {output_path}")


if __name__ == "__main__":
    main()
