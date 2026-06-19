# Lessons Learned

## Format

Each lesson follows this structure:

```markdown
### YYYY-MM-DD | [Context]
**What happened:** [What drifted, what was corrected, or what was learned]
**Rule:** [Concrete rule to apply on future runs]
```

## Entries

### 2026-06-16 | Mixed search-result types
**What happened:** Live `linkedin-post-search` runs can return both `post` and `comment` items in the same dataset when comment scraping is enabled.
**Rule:** Normalize dataset items by type before scoring. Do not assume one dataset row equals one post.

### 2026-06-16 | Run metadata versus dataset truth
**What happened:** A live Apify run showed useful dataset items even though the top-level run billing counters looked like zero post events.
**Rule:** Inspect the dataset directly before declaring a search empty or zero-result.

### 2026-06-16 | Promo saturation on LinkedIn
**What happened:** Broad LinkedIn category queries surface large amounts of hiring, recruiter, vendor, portfolio, and self-branding content before they surface real buyer pain.
**Rule:** Hard-drop promo and hiring noise first, then score the smaller kept set.

### 2026-06-16 | Post fit versus author fit
**What happened:** Some posts exposed the right operating language even when the author was a consultant, recruiter, student, or vendor rather than a buyer.
**Rule:** Separate `post fit` from `author fit`, and keep buyer confidence explicit instead of implied.

### 2026-06-16 | Search then deepen
**What happened:** The dedicated comments actor returned cleaner commenter language and nested replies than the broad search actor.
**Rule:** Use `linkedin-post-search` for discovery and `linkedin-post-comments` only after shortlisting posts.

### 2026-06-16 | No GTM default
**What happened:** It is easy to translate every offer into revenue or GTM language even when the offer is really about risk, operations, infrastructure, or procurement pain.
**Rule:** Start from the offer's real operating nouns and failure modes, not from sales-language reflexes.

### 2026-06-16 | Freshness clarity
**What happened:** LinkedIn discovery works best with broader actor windows like `month`, but reports can become misleading if that is described as a real-time feed.
**Rule:** Always report the actor `postedLimit` separately from any stricter post-run date cutoff.

### 2026-06-16 | Role-anchor drift on LinkedIn
**What happened:** Queries with explicit role strings like `director of IT` or `director IT operations` pulled recruiter and hiring posts faster than real operator pain posts.
**Rule:** On LinkedIn, use workflow pain language for discovery and treat titles or seniority as a post-run scoring filter unless the user explicitly wants hiring-market intelligence.

### 2026-06-17 | Abstract founder-stage language drifts fast
**What happened:** Queries like `product market fit`, `early traction`, `distribution problem`, and `warm intros` pulled a lot of founder advisors, newsletters, fundraising talk, and generic thought leadership when the real goal was founder pain discovery.
**Rule:** For founder-stage offers, search the operating transition instead of the abstract startup concept. Prefer phrases like `first 10 customers`, `no repeatable pipeline`, `founder still doing sales`, and `technical founder doing sales`.

### 2026-06-17 | Soft founder bias helps, but it is not enough
**What happened:** Adding `authorKeywords: founder` improved LinkedIn hit quality for founder ICP runs, but many results still came from founder-service sellers, GTM advisors, and coaching content.
**Rule:** Use a light founder author bias when founders are the ICP, then hard-drop advisor and seller content unless the post contains concrete operator detail worth borrowing.

### 2026-06-17 | Buying prediction outranks pain intensity
**What happened:** Some of the best senior-buyer signals were not rants or explicit complaints. They showed up as evaluation, planning, governance, and strategic-language posts that still predicted likely interest in the offer.
**Rule:** Rank LinkedIn hits by how predictive they are of buying interest, not by how emotionally painful they sound. Use pain, strategy, comparison, and governance language as evidence for that prediction.

### 2026-06-17 | First-person beats advice voice
**What happened:** Posts written in first person about the author's own company, workflow, evaluation, or frustration were much more predictive than polished second-person advice posts telling other people what they should do.
**Rule:** Up-rank first-person self-report and down-rank second-person advice or third-person commentary unless the post still contains concrete buyer evidence.

### 2026-06-17 | Consultant voice is visibility, not buyer intent
**What happened:** Some second-person advice posts were still useful because they sat in front of the right audience, but they were weak direct-sale signals and often came from consultants, influencers, or advisors rather than buyers.
**Rule:** Treat consultant or influencer advice posts as `referral_channel` or `audience_leverage` unless there is direct evidence that the author is also a buyer. Keep them out of the direct-buyer queue by default.

### 2026-06-18 | Goodput beats visibility
**What happened:** Broad relevance and audience reach were being treated too generously, even when the kept posts were weak engagement opportunities.
**Rule:** Optimize LinkedIn discovery for goodput. A hit only counts as success when it exposes substantive external discussion and a credible public-engagement angle after promo, hiring, and slop suppression.

## Active Rules

1. Read `lessons.md` before building queries.
2. Reuse domain and URL notes as priors, not truth.
3. Normalize mixed search-result types before scoring.
4. Inspect dataset items directly before calling a run empty.
5. Separate post relevance from buyer certainty.
6. Hard-drop hiring, recruiter, portfolio, and self-promo noise first.
7. Use the comments actor only after shortlisting.
8. Keep the language tied to the real operating domain, not default GTM language.
9. Report `postedLimit` and actual age cutoff separately.
10. Do not use role-title phrases as default discovery queries on LinkedIn when buyer-pain posts are the goal.
11. For founder-stage offers, prefer concrete transition-state queries over abstract PMF or traction language.
12. A founder author bias can help retrieval, but post content still decides fit.
13. On LinkedIn, predictive buying signals matter more than raw pain intensity.
14. First-person self-report is a stronger signal than second-person advice language.
15. Consultant and influencer posts can be commercially useful without being direct-buy signals.
16. Visibility-only relevance does not count as success. Optimize for goodput.
