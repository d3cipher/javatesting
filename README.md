# Abhinav LinkedIn Post Automation

Automatically finds one high-signal piece of news from the Indian food-business
ecosystem, analyses it, and produces a ready-to-publish LinkedIn post kit in
Abhinav's voice — **3 post variations + a full visual kit** — every Tue/Wed/Thu
morning IST.

## How it works

```
generate_post.py
  → Claude Opus 4.8 + server-side web search (last 7 days of Indian food news)
  → picks the best item by teaching-angle criteria
  → writes 3 posts (long / short / carousel) + visual kit + recommendation
  → saves posts/YYYY-MM-DD.md
```

The entire editorial brief — Abhinav's voice rules, content guardrails,
frameworks, and the exact output structure — lives in
[`prompts/system_prompt.md`](prompts/system_prompt.md). Edit that file to tune
the voice; no code changes needed.

## Run locally

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-ant-...
python generate_post.py            # writes posts/<today>.md
python generate_post.py --stdout   # also prints to console
```

## Scheduled runs (GitHub Action)

[`.github/workflows/linkedin-post.yml`](.github/workflows/linkedin-post.yml)
runs the script **Tue/Wed/Thu at 08:00 IST** and commits the generated kit to
the repo. It also has a **manual trigger** ("Run workflow" in the Actions tab).

### Required setup (one time)

The workflow needs the API key as a repository secret:

1. Repo → **Settings → Secrets and variables → Actions → New repository secret**
2. Name: `ANTHROPIC_API_KEY` — Value: your Anthropic API key

Until that secret is added, scheduled runs will fail at the generate step.
Everything else (code, schedule, permissions) is ready.

## Output

Each run produces `posts/YYYY-MM-DD.md` containing:

- News summary + source link
- Why it matters for Abhinav's audience
- 3 post variations (long teaching / short sharp / carousel)
- Visual kit (real photo idea, AI image prompt, 10-slide carousel, Canva brief)
- Recommendation (top pick, best post time, engagement plan)
- Hashtag bank
