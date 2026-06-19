---
name: linkedin-pain-discovery
description: Turn an offer URL or offer summary into predictive LinkedIn search queries and run Apify-backed LinkedIn search to find posts and comments that signal likely buying interest, real operating need, or useful public engagement context. Use when the user asks to find pain, buying signals, complaint posts, operator conversations, or comment opportunities on LinkedIn for a product, offer, or ICP.
---

# LinkedIn Pain Discovery

Convert an offer into ranked LinkedIn conversations that are predictive of
buyer interest and worth public engagement across the industry, not just in a
direct-buyer queue.

## Use This Skill To Produce

- A compact summary of the offer, ICP, and likely buyer language
- 8-20 LinkedIn search queries grouped by predictive signal family
- One or more bounded Apify runs using LinkedIn post search
- Ranked posts with predictive strength, evidence, fit, and a comment or
  outreach angle
- A track split across base direct-demand retrieval and additive
  visibility-leverage retrieval
- An outcome split across `direct_buyer`, `visibility_leverage`, or `discard`
- A surface split across `buyer_authored`, `competitor_audience`,
  `creator_audience`, `community_audience`, or `partner_audience`
- A goodput run ledger that records `query -> seeds -> scraped threads -> external substantive discussion -> goodput opportunities -> posted engagement`

## Inputs

- Prefer an offer URL. If absent, use a short offer description.
- Optional: ICP, target roles, target companies, excluded author types, time
  window, spend cap, or whether to deepen into comments.

## Brand-Building Frame

- Treat this skill as a recurring industry-search and brand-building system, not a one-shot direct-buyer list.
- Dedupe exact posts and near-duplicate reposts, not authors forever.
- Repeated appearances from the same author, company, or topic cluster can be good when they expose fresh operator context, audience access, or buying prediction.
- Classify kept hits into repeat status:
- `net_new`
- `known_good_repeat`
- `new_voice_in_known_cluster`
- `already_engaged_surface`
- Penalize repetition only when it is recycled self-promo, consultant bait, influencer farming, or low-substance AI slop.

## Rules

- Before building queries, inspect skill-local memory under `memory/domains/`
  `memory/urls/`, and `memory/icps/` when an ICP is present.
- Inspect the resolved `memory/seed_packs/` note before inventing fresh search terms so proven queries, authors, and company clusters get reused.
- Inspect the resolved `memory/run_ledgers/` note before spending more so the run is measured against prior goodput, not just raw recall.
- Inspect the resolved `memory/comments/` note before drafting a comment so the
  run stays aware of prior public engagement.
- Review `memory/lessons.md` first for global rules learned across prior runs.
- Treat `memory/domains/` as reusable domain tuning and `memory/urls/` as
  offer- or page-specific tuning.
- Treat `memory/icps/` as the highest-signal note for an exact `offer + buyer
  lens` pairing.
- Separate `strategy` from `surface_family`.
- Strategy answers `why this is worth engaging commercially`.
- Surface family answers `whose authored surface or audience produced the
  signal`.
- Use `buyer_authored` for direct operator posts and `competitor_audience`,
  `creator_audience`, `community_audience`, or `partner_audience` when the
  thread matters because of adjacent audience access rather than direct
  authorship.
- Reuse stable tuning from memory unless fresh live results contradict it.
- Optimize for `goodput`, not raw relevance or visibility.
- A hit only counts as success when it exposes substantive external discussion and a credible public-engagement angle after promo, hiring, and slop suppression.
- Treat this as industry search and engagement. `direct_buyer` is one lane,
  not the whole system.
- Never let competitor, influencer, partner, or adjacent-offer surface
  tracking replace direct pain, topic, symptom, or recommendation retrieval.
- A full run should usually keep one base direct-demand track such as
  `direct_buyer + buyer_authored`, then add one or more visibility-leverage
  tracks such as `visibility_leverage + creator_audience` or
  `visibility_leverage + competitor_audience`.
- The top-level question is not `is this pain`. The top-level question is
  `is this predictive that this person or company would want what we sell`.
- Search for concrete pains, symptoms, trigger events, broken workflows, and
  operator language, not just category keywords.
- Use pain, strategic planning, evaluation, governance, and recommendation
  language as evidence fields, not as separate goals. They only matter when
  they improve buying prediction.
- Do not let the query set drift toward GTM or sales language unless the offer
  is actually about GTM or sales.
- LinkedIn is much more promo-heavy than Reddit. Hard-drop hiring, recruiter,
  course, newsletter, portfolio, agency, consultant-pitch, and official vendor
  thought-leadership posts unless the user explicitly wants supply-side or
  competitor research.
- Apply a second penalty layer for low-substance AI slop so buzzword-heavy
  posts do not outrank real buyer signals.
- Start with domain nouns plus workflow language, then narrow using the
  language that actually surfaces useful posts.
- Keep the first pass cheap. Do not scrape reactions, and do not deepen into
  comments until posts are promising.
- Treat LinkedIn as signal discovery. It is evidence of language and urgency,
  not proof of TAM.
- Always report the `postedLimit used` separately from the `actual age cutoff
  applied`.
- Never describe a queue as `last 48 hours`, `fresh`, or `live opportunities`
  unless posts were explicitly filtered to a true rolling cutoff from
  `postedAt.date` or `createdAt`.
- If an ICP is provided, use it as a scoring prior, not a hard gate.
- Prefer title and seniority words as post-run scoring signals, not as the main
  search phrase. On LinkedIn, literal title queries often drift into recruiter
  and hiring posts faster than buyer signals.
- Separate `post fit` from `author fit`. A post can be highly relevant even
  when the author's exact buyer status is unclear.
- Report whether each kept hit is `net new`, `repeat from known-good cluster`,
  or `already engaged in this cluster`.
- LinkedIn gives stronger author evidence than Reddit, but title lines still do
  not prove the person owns the problem. Keep `buyer confidence` honest.
- Classify each kept hit by `signal family`, `buyer seniority`, and
  `expression mode`, and `speaker perspective`, but use those as explanatory
  evidence for buying prediction rather than as the end goal.
- Higher-seniority buyers are less likely to rant and more likely to talk in
  evaluation, governance, planning, benchmarking, or strategic language.
- First-person self-report is usually the strongest linguistic evidence of a
  real signal. Second-person advice language is much more likely to be
  consultant content, thought leadership, or generic teaching unless it also
  includes concrete self-report.
- Separate `direct-sale prediction` from `visibility value`.
  Consultant, influencer, and advisor posts can still be useful for visibility leverage while being weak direct-sale signals.
- When the strategy is `visibility_leverage`, prefer
  seeded named competitors, creators, consultants, communities, or partners
  before inventing wider open-search queries.
- Normalize mixed dataset items before scoring. The post-search actor can
  return both `post` and `comment` items in the same dataset.
- After ranking, classify each surviving hit into an action type:
  `engage_now`, `deepen_now`, or `discard`.
- Default to `engage_now` when a useful public contribution is possible.
- Use `deepen_now` when author-level fit looks strong but the post still needs more context before choosing a public comment or private follow-up.
- When asked for a comment, write a post-specific comment that references
  concrete facts from the post and gives real help. Do not generate generic
  example comments.
- Do not reuse the same comment angle against the same author, company, or
  topic cluster when the comment log shows it was used recently.
- Before drafting a comment, classify the post using
  `references/comment-modes.md`.
- Comments should sound like a practitioner, not a marketer: casual, concrete,
  and useful. Avoid pitches unless the user explicitly wants a commercialization
  pass.
- Prefer 1-3 short paragraphs over one dense block.
- Avoid em dashes, semicolons, and colon-heavy phrasing in drafted comments
  because they read overly polished or AI-shaped.
- Prefer plainspoken wording over compressed, high-density phrasing.
- Hard-drop obvious self-promo, hiring, recruiter spam, newsletter bait,
  webinar invites, portfolio showcases, and pure product-launch posts unless
  the user explicitly wants those.
- Down-rank authors or companies that repeatedly surface but mostly through
  self-promo, recycled advice, or audience-farming behavior.
- Verify the live Actor schema before running the scraper.
- Prefer the Apify tool surface when it is available in the current run.
- Otherwise use an authenticated `apify` CLI session.
- Use the result template in `assets/finding-template.md`.

## Workflow

1. Inspect memory.
   - Read `memory/lessons.md` first.
   - Resolve the base direct-demand track first.
   - Then resolve additive surface tracks one by one so buyer-authored pain
     priors and audience-surface priors stay separate.
   - If a URL is available, run
     `python3 scripts/resolve_memory.py --url "<offer_url>" --icp "<icp>" --strategy "<strategy>" --surface-family "<surface_family>" --scaffold`
     when an ICP is present, otherwise omit `--icp`.
   - Use the script output to find the matching domain note and URL note.
   - If an ICP note exists, treat it as the primary prior for that exact run
     shape.
   - Use the same script output to find the seed-pack, run-ledger, and comment
     notes for the exact strategy and surface-family combination being tuned.
   - Treat these notes as priors, not truth. Live results can override them.

2. Read the offer.
   - Open the URL or inspect the provided summary.
   - Extract: ICP, promised outcome, broken alternatives, costly symptoms,
     urgency triggers, and named tools or competitors.

3. Translate the offer into predictive signal primitives.
   - Build 3-6 concrete situations that would make a buyer more likely to want
     the offer.
   - Build the phrases prospects would type when they are in those situations.
   - Build adjacent symptom phrases, trigger-event phrases, evaluation phrases,
     and tool-complaint phrases.
   - If an ICP is given, extract the strongest observable proxies: role words,
     company type, company stage, team shape, workflow, ownership, and urgency
     triggers.
   - Use `references/pain-query-framework.md`.

4. Build query families.
   - Build the retrieval stack in this order:
   - base direct-demand track: pain, topic, symptom, trigger-event,
     recommendation, and evaluation retrieval from likely buyer-authored
     surfaces
   - additive visibility-leverage tracks: competitors, influencers, consultants,
     communities, partners, or adjacent offers speaking to the same audience
   - Do not drop the base direct-demand track just because a surface track
     exists.
   - Build a surface map before expanding open search:
   - `buyer_authored`: direct operators or likely buyers talking about their
     own situation
   - `competitor_audience`: competitor founders, vendors, or adjacent offers
     with overlapping buyer audiences
   - `creator_audience`: consultants, advisors, educators, or influencers
   - `community_audience`: group, event, or media surfaces where the ICP
     gathers
   - `partner_audience`: service or tooling partners who touch the workflow
   - If the motion is `visibility_leverage`, start from
     named surface seeds first and only then widen into open query families.
   - Create 2-4 searches for each family:
   - recommendation or alternatives
   - comparison or shortlist
   - broken workflow or complaint
   - scale transition or strategic planning
   - vendor, budget, renewal, or governance
   - trigger event or urgency
   - Add at least one anchored variant when the raw phrase can collide with
     general self-branding or consumer topics.
   - Do not default to literal title-led searches like `director of IT` or
     `director procurement` when the goal is buyer pain discovery.
   - Keep searches short and human. Prefer phrases users would post, not
     internal positioning copy.

5. Choose the search shape.
   - Discovery mode defaults:
   - `maxPosts=5` to `10`
   - `postedLimit="month"` or `"week"`
   - `sortBy="relevance"`
   - `profileScraperMode="short"`
   - `scrapePages=1`
   - `scrapeComments=false`
   - `scrapeReactions=false`
   - Deepening mode defaults:
   - shortlist 3-5 posts from pass 1
   - use `harvestapi/linkedin-post-comments`
   - `maxItems=5` to `15`
   - `postedLimit="month"` or a tighter window if recency matters
   - `scrapeReplies=true`
   - Do not use reactions by default. Reaction-only engagement is weaker than
     comment text for pain discovery.

6. Run the Actor.
   - Fetch schema and confirm any field changes against
     `references/apify-linkedin-actors.md`.
   - If the Apify tool surface is available:
   - use the equivalent actor-details, actor-run, and dataset-items flow
   - keep the first pass bounded with a small spend cap when supported
   - If the Apify tool surface is not available but the `apify` CLI is
     authenticated:
   - run `apify actors info harvestapi/linkedin-post-search --input` to confirm
     the input schema
   - save the actor input JSON to a local file
   - run `apify call harvestapi/linkedin-post-search --input-file <input.json> --silent --json`
   - inspect the returned run metadata and fetch items with
     `apify datasets get-items <datasetId>`
   - save dataset items to a local JSON file
   - run
     `python3 scripts/normalize_apify_search_results.py --input <dataset.json>`
   - If neither path exists, say that live LinkedIn scraping is blocked and
     stop instead of pretending the run happened.

7. Rank and filter.
   - Start with hard exclusions:
   - explicit self-promo or demand-gen posts for the author's own service
   - official brand or vendor page content
   - hiring posts, recruiter posts, job-share posts, or `open to work` project
     showcases
   - launch posts, webinar promos, newsletters, lead magnets, and direct demo
     asks
   - identical repost spam or engagement-bait polls
   - Then classify each surviving post on:
   - `signal family`
   - `buyer seniority`
   - `expression mode`
   - `speaker perspective`
   - `surface family`
   - `commercial class`
   - Then score each surviving post on:
   - offer relevance
   - post-level ICP fit
   - author-level buyer likelihood
   - ownership likelihood
   - timing or urgency
   - operator or strategic detail
   - engagement opportunity
   - buying prediction
   - visibility or referral value
   - Use explicit evidence only: role lines, company clues, post content,
     workflow nouns, tool mentions, hiring or stage language, and commercial
     context.
   - Use this speaker-perspective guide:
   - `first_person_self_report`: `I`, `we`, `our team`, `our company`, or
     similar language describing lived conditions, active evaluation, or a real
     operating change
   - `second_person_advice`: `you`, `founders need to`, `teams should`, or
     similar teaching language that often signals advisory or thought-leadership
     content
   - `third_person_commentary`: general market commentary, trend analysis, or
     outside observation about what other companies are doing
   - Up-rank first-person self-report and penalize second-person advice or
     third-person commentary unless they still contain concrete evidence that
     predicts buying interest.
   - Use this commercial-path guide:
   - `direct_buyer`: the author or company appears likely to want the offer
     directly
   - `visibility_leverage`: the post is worth engaging because the audience,
     thread, or nearby operator discussion can build visibility with the right
     market even if the author is not a direct buyer
   - `discard`: no commercial value worth acting on
   - Second-person advice posts from consultants, advisors, or category
     influencers usually belong in `visibility_leverage`, not `direct_buyer`,
     unless there is direct evidence that they are also a buyer.
   - Also assign repeat status:
   - `net_new`
   - `known_good_repeat`
   - `new_voice_in_known_cluster`
   - `already_engaged_surface`
   - Apply title and seniority scoring after retrieval. Up-rank authors whose
     role lines indicate likely buyer ownership, such as `Director`, `Head`,
     `VP`, `CIO`, `Procurement`, `Strategic Sourcing`, `Vendor Governance`,
     `IT Operations`, or `Enterprise Systems`.
   - If the author cannot be classified, keep the post if the post is still
     predictive and the context is strong.
   - Use this prediction scale:
   - `strong`: strong evidence the author or company is likely to want the
     offer soon as a direct buyer
   - `moderate`: meaningful evidence of fit or need, but not enough to assume
     near-term direct appetite
   - `weak`: useful language, audience, or adjacent context, but low direct
     buying prediction
   - `none`: noise, promo, or context that should not be treated as a direct
     buying signal
   - Apply slop penalties for:
   - generic AI buzzword stuffing without concrete operating detail
   - polished thought-leadership structures with no lived failure mode
   - impossible or ungrounded claims with no evidence
   - vague build-in-public or self-branding content that does not expose a real
     pain or buying signal
   - content that reads like pipeline bait more than a lived operating problem
   - Then assign an action type:
   - `engage_now`: strong enough to write the comment or outreach now
   - `deepen_now`: promising, but pull more thread or author context before
     engaging
   - `discard`: low-fit, promo, slop, or no credible engagement path
   - Use `references/linkedin-engagement-rubric.md`.

8. Present the findings.
   - Use the structure in `assets/finding-template.md`.
   - State both the Actor `postedLimit` and any stricter post-run age cutoff.
   - Report the shared goodput funnel:
   - `query count`
   - `seed count`
   - `scraped threads`
   - `external substantive discussion`
   - `goodput opportunities`
   - `posted engagement`
   - Report the outcome split clearly so direct-buyer and visibility-leverage
     opportunities do not get blended together.
   - Report the track split clearly so direct pain/topic opportunities stay
     separate from competitor, influencer, and audience-surface opportunities.
   - Report the surface split clearly so competitor, creator, community, and
     buyer-authored motions do not get blended together.
   - Show the search family that found each post.
   - Include the predictive strength, why it is predictive, the commercial
     class, the surface family, the evidence snippet, the repeat status, the
     action type, and a suggested comment or outreach angle.
   - If the user asks for a comment, provide a concrete draft for the
     highest-priority posts. The draft must be specific to the post, not a
     generic template.
   - Note the `comment mode` used for each drafted comment when it affects tone
     or structure.

9. Update memory.
   - Update `memory/lessons.md` when a lesson should apply across domains and
     future offers.
   - Update the domain note when the learning is reusable across the company or
     category.
   - Update the URL note when the learning depends on a specific page, wedge,
     ICP, or offer framing.
   - Update the ICP note when the learning depends on a specific buyer lens,
     such as `Director IT`, `AI founders`, or `bank risk leaders`.
   - Update the seed-pack note when a query, author, company cluster, or
     surface family proves durable enough to reuse.
   - Update the run-ledger note after every live run using the normalizer
     output so all future comparisons use the same funnel.
   - Update the comment note when a comment is drafted, posted, edited,
     ignored, or gets a meaningful response.
   - Record what worked, what drifted, which signal families, author types,
     companies, and topic clusters were predictive, which authors or companies
     deserve active follow-up after posting, and which repeats were useful versus repetitive
     noise.

10. Iterate only after reviewing pass 1.
    - Expand the best-performing wording into follow-up searches.
    - Deepen into comments only after the broad wording is proven.
    - Re-seed later runs from known-good authors, companies, and topic
      clusters before inventing a fully new query set.

## Deliverable Format

- `Offer summary`: ICP, outcome, predictive conditions, triggers
- `Query set`: grouped by predictive signal family
- `Run config`: the Actor input actually used
- `Freshness`: `postedLimit used`, whether a stricter age cutoff was applied,
  and the exact cutoff rule when relevant
- `Goodput`: `query count`, `seed count`, `scraped threads`, `external substantive discussion`, `goodput opportunities`, `posted engagement`, and the primary failure mode
- `Track split`: counts for `direct_demand` and `visibility_leverage`
- `Outcome split`: counts for `direct_buyer`, `visibility_leverage`, and `discard`
- `Surface split`: counts for `buyer_authored`, `competitor_audience`,
  `creator_audience`, `community_audience`, and `partner_audience`
- `Findings`: ranked list from `assets/finding-template.md`, including
  `predictive strength`, `why predictive`, `signal family`,
  `buyer seniority`, `expression mode`, `speaker perspective`, `surface family`,
  `post fit`, `author fit`, `commercial class`, `buyer confidence`, `repeat status`, `action type`,
  and any exclusion or slop flags
- `Action`: for each kept hit, include `action type` and, when
  requested, a concrete draft comment or outreach angle
- `Comment tracking`: the resolved comment note path and any entries that
  should be added or updated
- `Run ledger`: the resolved run-ledger path and the row that should be appended
- `Memory updates`: note files created or updated, and the main tuning captured
- `Next moves`: follow-up queries, author or company surface expansions, or
  comment-deepening steps for `deepen_now` hits
