# LinkedIn Signal Finder

LinkedIn Signal Finder is a Codex and Claude Code plugin for turning
an offer into real LinkedIn posts and comments that reveal commercial
opportunity in the open.

It is built for public-signal discovery, language capture, and comment or
outreach planning. Instead of guessing how an industry talks on LinkedIn, it
helps you find the public posts where people are already exposing the need,
the evaluation motion, the strategic condition, or the audience context that
makes the offer relevant.

## What the plugin provides

- A `linkedin-pain-discovery` skill under `skills/linkedin-pain-discovery/`
- Query-building guidance under `references/`
- A LinkedIn-specific engagement rubric and comment-mode guide
- Skill-local memory for domain, URL, ICP, seed-pack, run-ledger, and comment notes
- ICP-specific memory notes so each offer plus buyer lens can preserve its own tuning
- A helper script to resolve and scaffold memory note paths
- A helper script to normalize mixed Apify dataset items into grouped posts plus the shared goodput funnel
- Codex marketplace metadata at `.codex-plugin/plugin.json`
- Claude Code marketplace metadata at `.claude-plugin/plugin.json`

## Best for

- finding predictive public buyer signals and buying context on LinkedIn before writing outbound
- finding visibility-leverage threads worth engaging in
- pressure-testing whether a wedge has live LinkedIn signal
- surfacing posts worth public comments, connection requests, or follow-up
- separating raw search volume from the smaller set of truly usable posts
- learning the exact language buyers use around a hard workflow problem

## What it does

The plugin adds a research skill that:

- reads an offer URL or short offer summary
- translates the offer into predictive LinkedIn signal queries
- runs bounded Apify-backed discovery against public LinkedIn post search
- filters hiring noise, self-promo, weak-fit thought leadership, and AI slop
- measures every run as `query -> seeds -> scraped threads -> external substantive discussion -> goodput opportunities -> posted engagement`
- reports the retrieval contract as `raw surfaces -> engage_now -> discard`
- splits the kept set into `direct_buyer`, `visibility_leverage`, or `discard`
- ranks the best posts by buying prediction, fit, urgency, and engagement opportunity
- inspects post comments only after a hit already qualifies for engagement and
  comment context will improve the reply
- drafts thread-specific public comments or outreach angles when asked

## Runtime requirements

This plugin ships a skill. It does not bundle its own MCP server or app
connector.

It works inside Codex by using the tools already available in the current run.

### Required

- Codex plugin support with skill loading enabled
- `python3` for the bundled helper scripts
- an authenticated local `apify` CLI session or an Apify tool surface in the
  current run

### What happens without them

- without Apify tooling, the plugin can still build the offer summary,
  predictive conditions, query sets, and ranking framework
- without live LinkedIn scraping, it should say that live discovery is blocked
  instead of pretending the run happened

## How it works

1. Read skill-local memory notes for domain, URL, ICP, seed-pack, and run-ledger tuning.
2. Break the offer into predictive conditions, trigger events, and industry language.
3. Build short LinkedIn-native query families.
4. Run a bounded Apify search against `harvestapi/linkedin-post-search`.
5. Normalize the returned dataset into grouped posts plus linked comments and a ready-to-paste run-ledger row.
6. Rank posts, penalize hiring/self-promo/AI slop, and classify each hit into
   commercial outcomes plus action types.
7. Inspect the best posts with `harvestapi/linkedin-post-comments` only after a
   hit already qualifies for engagement and comment context will improve the
   reply.
8. Draft casual, thread-specific public comments or outreach angles when asked.

## Retrieval contract

- The returned queue is `raw surfaces -> engage_now -> discard`.
- There is no watchlist or maybe-later result bucket in the published contract.
- `direct_buyer` and `visibility_leverage` are explanation lanes inside the
  kept `engage_now` set, not separate queues to babysit.

## Usage

Example prompts:

- Find LinkedIn industry signals for `https://audienti.com/exo` and show the best posts.
- Turn this offer into LinkedIn search queries, findings, and comment angles.
- Find real LinkedIn conversations where this ICP is describing the problem.
- Run LinkedIn industry search and engagement for this offer and tell me what I should write.

## Repository layout

```text
.codex-plugin/plugin.json
.claude-plugin/plugin.json
skills/linkedin-pain-discovery/SKILL.md
skills/linkedin-pain-discovery/assets/finding-template.md
skills/linkedin-pain-discovery/references/apify-linkedin-actors.md
skills/linkedin-pain-discovery/references/comment-modes.md
skills/linkedin-pain-discovery/references/linkedin-engagement-rubric.md
skills/linkedin-pain-discovery/references/pain-query-framework.md
skills/linkedin-pain-discovery/scripts/normalize_apify_search_results.py
skills/linkedin-pain-discovery/scripts/resolve_memory.py
skills/linkedin-pain-discovery/memory/README.md
skills/linkedin-pain-discovery/memory/lessons.md
skills/linkedin-pain-discovery/memory/domains/
skills/linkedin-pain-discovery/memory/icps/
skills/linkedin-pain-discovery/memory/run_ledgers/
skills/linkedin-pain-discovery/memory/seed_packs/
skills/linkedin-pain-discovery/memory/urls/
skills/linkedin-pain-discovery/memory/templates/
```

## Validation

```bash
python3 /Users/williamflanagan/.codex/skills/.system/plugin-creator/scripts/validate_plugin.py .
python3 /Users/williamflanagan/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/linkedin-pain-discovery
python3 skills/linkedin-pain-discovery/scripts/resolve_memory.py --url https://example.com --icp "AI startup founders"
python3 skills/linkedin-pain-discovery/scripts/normalize_apify_search_results.py --input sample.json
```

The memory resolver command is a read-only smoke test when run without
`--scaffold`.

## Marketplace source

Marketplace entries can reference this repository:

```text
https://github.com/audienti/linkedin-pain-finder.git
```

For the Audienti Codex marketplace catalog, the entry should use:

```json
{
  "name": "linkedin-pain-finder",
  "source": {
    "source": "url",
    "url": "https://github.com/audienti/linkedin-pain-finder.git"
  },
  "policy": {
    "installation": "AVAILABLE",
    "authentication": "ON_INSTALL"
  },
  "category": "Sales"
}
```

## License

Copyright (c) 2026 OMALab, Inc. All rights reserved.

This plugin is not open source. Wholesale copying, redistribution, resale, or
publication of substantial portions requires prior written permission. Fair
use, short quotations, references, summaries, links, and commentary are not
limited. Attribution to OMALab, Inc. and a link to this repository are
requested when quoting or referencing the work.
