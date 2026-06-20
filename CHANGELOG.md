# Changelog

## 0.1.1 - 2026-06-20

- Renamed the user-facing plugin surface to LinkedIn Signal Finder.
- Tightened the publish contract to `raw surfaces -> engage_now -> discard`.
- Added marketplace-source documentation for Audienti marketplace publishing.

## 0.1.0 - 2026-06-16

Initial release.

- Added a standalone `linkedin-pain-discovery` skill under
  `skills/linkedin-pain-discovery/`.
- Set the v1 retrieval path to Apify-backed public LinkedIn search:
  `harvestapi/linkedin-post-search` for discovery and
  `harvestapi/linkedin-post-comments` for deepening shortlisted posts.
- Added a mixed-result normalizer script so post-search datasets can be grouped
  into posts plus linked comments before scoring.
- Added LinkedIn-specific filtering rules for hiring posts, recruiter posts,
  self-promo, vendor thought-leadership bait, and AI slop.
- Added skill-local memory scaffolding for global lessons plus domain- and
  offer-specific tuning.
- Added ICP-specific memory support so the skill can preserve tuning for exact
  `offer + buyer-lens` combinations instead of only domain-wide notes.
