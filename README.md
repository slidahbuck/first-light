# First Light

A personal daily intelligence brief for a Honolulu-based business person. Covers Hawaii news, business, AI, and leadership — delivered as a website and podcast each morning.

**Domain:** firstlightdaily.com
**Stack:** Markdown + Astro + Cloudflare Pages + Kokoro TTS (local)

## Project Structure

```
firstlight/
├── content/          # Daily content Markdown files (YYYY-MM-DD.md)
├── audio/            # Generated MP3 files (gitignored — stored in R2)
├── audio-scripts/    # Audio scripts transformed from content
├── astro/            # Astro static site generator
│   └── src/
│       ├── pages/    # index, archive, [date] routes
│       ├── layouts/  # BaseLayout
│       ├── components/
│       ├── lib/      # Content loader (reads ../content/)
│       └── styles/   # Global CSS
├── pipeline/         # Daily build scripts (Python)
│   ├── run_daily.py          # Orchestrator (4:30 AM HST)
│   ├── pull_sources.py       # RSS feed fetching
│   ├── rank_stories.py       # v3.2 story scoring
│   ├── draft_cards.py        # Markdown content generation
│   ├── generate_audio_script.py  # Content → spoken script
│   ├── generate_audio.py     # Kokoro TTS (local)
│   ├── update_rss.py         # Podcast RSS feed
│   ├── deploy.py             # Astro build + Cloudflare deploy
│   └── notify.py             # Email + Twilio text
├── config/
│   ├── sources.yaml          # Approved RSS feeds (from source matrix v3)
│   └── editorial.yaml        # Scoring weights, module config, watchlist
└── tests/
```

## Running Locally

```bash
cd astro
npm install
npm run dev        # Dev server at localhost:4321
npm run build      # Static build to ../dist/
```

## Editorial Spec (Key Rules)

- **"Why it matters to you"** must have TWO sentences: immediate impact + specific leading indicator. No vague "watch for developments."
- **Three-tier story flow:** Day 1-2 full card → Day 3+ compressed in Running Stories → 2+ no-update days drops to Watchlist
- **Source labeling:** Civil Beat always labeled. OpenAI/Anthropic always "Company announcement." No far-left/far-right sources.
- **Module placement:** A story appears in WYNTKT OR its category, not both (except Running Stories dual-appearance carve-out).

## Last Session (Session 1 — May 25, 2026)

### Completed
- [x] Project structure created
- [x] Astro site initialized with layout, pages (index, archive, [date]), styles
- [x] One sample day content (2026-05-25.md) — all modules except Running Stories/Watchlist (not applicable for Day 1)
- [x] Site builds and renders locally (dev server confirmed working)
- [x] Pipeline skeleton scripts created (all 8 scripts + orchestrator)
- [x] Config files created (sources.yaml with 12 feeds, editorial.yaml with scoring/module config)

### Not Yet Done
- [ ] Cloudflare account creation and Pages setup
- [ ] Domain registration (firstlightdaily.com)
- [ ] Kokoro TTS installation and first audio generation
- [ ] RSS feed pulling (Phase 2)
- [ ] Claude API integration for card drafting (Phase 2)
- [ ] Audio script transformation implementation (Phase 2)
- [ ] Podcast RSS feed (Phase 3)
- [ ] Email/text notifications (Phase 3)
- [ ] Scheduled daily run via launchd (Phase 3)

### Open Decisions
- Voice selection: af_sky vs am_michael — user to decide after listening test
- Voice cloning: deferred until ~2 weeks of daily listening
- GitHub repo is currently public — consider making private before adding any config with personal details

### Next Session Should
1. Set up Cloudflare account + Pages + domain
2. Install Kokoro TTS and generate first audio from sample day
3. Begin Phase 2: implement RSS pulling from top 5-8 feeds
4. Implement audio script transformation rules
