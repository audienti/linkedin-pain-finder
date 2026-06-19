# Apify LinkedIn Actor Notes

Use this file to verify the live search and comments actors before running
LinkedIn pain discovery.

These notes were grounded against live `apify` CLI checks on 2026-06-16.

## Primary Actors

### 1. Discovery

Actor:

```text
harvestapi/linkedin-post-search
```

Purpose:

- broad query-based discovery
- can search by free-text query, author URLs, company filters, or author
  keywords
- can optionally scrape comments or reactions, but keep those off for pass 1

Verify schema:

```bash
apify actors info harvestapi/linkedin-post-search --input
```

Key input fields observed live:

- `searchQueries`
- `maxPosts`
- `postedLimit`
- `postedLimitDate`
- `sortBy`
- `authorUrls`
- `authorsCompanies`
- `authorKeywords`
- `scrapePages`
- `scrapeComments`
- `maxComments`
- `scrapeReactions`
- `maxReactions`
- `profileScraperMode`

Discovery default:

```json
{
  "searchQueries": [
    "vendor management"
  ],
  "maxPosts": 5,
  "postedLimit": "month",
  "sortBy": "relevance",
  "profileScraperMode": "short",
  "scrapePages": 1,
  "scrapeComments": false,
  "scrapeReactions": false
}
```

Notes from the live run:

- When `scrapeComments=true`, the dataset can contain both `post` and `comment`
  items in the same result set.
- Broad category queries can return useful language, but they also pull large
  amounts of hiring, recruiter, self-promo, portfolio, and vendor thought
  leadership noise.
- Run metadata alone is not enough. On 2026-06-16, a run showed dataset items
  even though the top-level charged-event counts looked like zero. Inspect the
  dataset directly before declaring the run empty.

Typical call flow:

```bash
apify call harvestapi/linkedin-post-search --input-file input.json --silent --json
apify datasets get-items <datasetId> > search-results.json
python3 scripts/normalize_apify_search_results.py --input search-results.json
```

### 2. Comments Deepening

Actor:

```text
harvestapi/linkedin-post-comments
```

Purpose:

- enrich shortlisted posts with actual commenter language
- optionally include nested replies

Verify schema:

```bash
apify actors info harvestapi/linkedin-post-comments --input
```

Key input fields observed live:

- `posts`
- `maxItems`
- `postedLimit`
- `scrapeReplies`
- `profileScraperMode`

Deepening default:

```json
{
  "posts": [
    "https://www.linkedin.com/posts/example"
  ],
  "maxItems": 10,
  "postedLimit": "month",
  "scrapeReplies": true,
  "profileScraperMode": "short"
}
```

Notes from the live run:

- The comments actor returned clean comment items with actor metadata.
- Nested replies were present under `replies` when available.
- This is a better fit than `scrapeComments=true` on the search actor once the
  top posts are already shortlisted.

### 3. Optional Reactions

Actor:

```text
harvestapi/linkedin-post-reactions
```

Purpose:

- inspect who reacted to a post

Use sparingly:

- reactions are weaker than comment text for pain discovery
- only use if the user explicitly wants engagers or audience analysis

## Search Strategy Implications

- Pass 1 should stay on the search actor with no comments and no reactions.
- Pass 2 should deepen only the best posts with the comments actor.
- Query shaping matters more than actor complexity. The actor will return lots
  of noisy surface area if the search phrases are too broad or too category-led.
- Treat `authorKeywords` as an optional follow-up experiment, not the default
  retrieval gate. In live testing on 2026-06-16, a packed `authorKeywords`
  string for Director-level IT and Procurement returned zero posts, while the
  same pain domain worked when titles were scored after retrieval instead.
