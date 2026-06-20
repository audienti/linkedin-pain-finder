#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path


TOKEN_RE = re.compile(r"\d{8,}")
FIRST_PERSON_RE = re.compile(r"\b(i|we|my|our|me|us)\b", re.IGNORECASE)
SECOND_PERSON_RE = re.compile(r"\b(you|your|yours)\b", re.IGNORECASE)
REQUEST_RE = re.compile(
    r"\b(looking for|recommend|recommendation|what are you using|need help|struggling|any advice|anyone using|any suggestions)\b",
    re.IGNORECASE,
)
PAIN_RE = re.compile(
    r"\b(broken|manual|slow|friction|painful|stuck|vendor|renewal|qbr|support|handoff|escalation|delay|risk|compliance)\b",
    re.IGNORECASE,
)
STRATEGIC_RE = re.compile(
    r"\b(evaluating|shortlist|compare|comparison|governance|budget|planning|roadmap|renewal|benchmarking|decisioning|transition)\b",
    re.IGNORECASE,
)
PROMO_RE = re.compile(
    r"\b(book a demo|dm me|message me|newsletter|webinar|join us|launching|launched|free trial|book time|guide attached)\b",
    re.IGNORECASE,
)
HIRING_RE = re.compile(
    r"\b(hiring|we are hiring|open role|open position|recruiter|job opening|open to work)\b",
    re.IGNORECASE,
)
AI_SLOP_RE = re.compile(
    r"\b(10x|thought leader|game changer|vibe coded|vibecoded|agentic|unlock|revolutionize|disrupt)\b",
    re.IGNORECASE,
)
CONSULTANT_RE = re.compile(
    r"\b(consultant|advisor|fractional|agency|coach|creator|influencer|speaker)\b",
    re.IGNORECASE,
)
SELLER_SIDE_RE = re.compile(
    r"\b(founder|co-founder|ceo|expert|specialist|growth|services|i help|helping)\b",
    re.IGNORECASE,
)
CTA_RE = re.compile(
    r"\b(view my services|book an appointment|visit my website|book time|book a call)\b",
    re.IGNORECASE,
)
BUSINESS_CONTEXT_RE = re.compile(
    r"\b(qbr|scorecard|renewal|renewals|procurement|purchasing|supplier|suppliers|fulfillment|support portal|support case|support cases|ticket|tickets|escalation|escalations|contract|contracts|compliance|budget|approval|approvals|purchase order|purchase orders|rfp|operations|infrastructure|colo|colocation|data center|credit risk|underwriting|aml|risk team|vendor management|vendor governance|vendor performance)\b",
    re.IGNORECASE,
)
BUSINESS_ROLE_RE = re.compile(
    r"\b(cio|cto|coo|vp|vice president|director|head of|procurement|purchasing|operations|sourcing|supply chain|infrastructure|it\b|risk|aml|credit|compliance)\b",
    re.IGNORECASE,
)
URL_RE = re.compile(r"https?://\S+")
QUERY_TOKEN_RE = re.compile(r"[a-z0-9]{3,}")
QUERY_STOPWORDS = {
    "search",
    "page",
    "post",
    "activity",
    "linkedin",
    "using",
    "with",
    "this",
    "that",
    "latest",
    "week",
    "month",
    "year",
    "days",
}
BROAD_QUERY_TOKENS = {
    "vendor",
    "vendors",
    "supplier",
    "suppliers",
    "metrics",
    "scorecard",
    "management",
    "tool",
    "tools",
    "software",
    "system",
    "systems",
    "platform",
    "platforms",
    "performance",
    "tracking",
    "support",
    "governance",
    "review",
    "leverage",
    "accountability",
}


def load_items(path: str | None) -> list[dict]:
    if path:
        payload = Path(path).read_text()
    else:
        payload = sys.stdin.read()
    data = json.loads(payload or "[]")
    if not isinstance(data, list):
        raise ValueError("Expected a JSON array of Apify dataset items.")
    return [item for item in data if isinstance(item, dict)]


def numeric_tokens(value) -> set[str]:
    if value is None:
        return set()
    if isinstance(value, (dict, list)):
        text = json.dumps(value, sort_keys=True)
    else:
        text = str(value)
    return set(TOKEN_RE.findall(text))


def clean_text(value) -> str:
    if value is None:
        return ""
    if isinstance(value, (dict, list)):
        value = json.dumps(value, sort_keys=True)
    return str(value).strip()


def combine_text(parts: list) -> str:
    cleaned = []
    seen = set()
    for part in parts:
        text = clean_text(part)
        if not text:
            continue
        if text in seen:
            continue
        seen.add(text)
        cleaned.append(text)
    return "\n\n".join(cleaned)


def pick(*values):
    for value in values:
        if value not in (None, "", [], {}):
            return value
    return None


def nested_value(item: dict, *paths: tuple[str, ...]):
    for path in paths:
        current = item
        ok = True
        for key in path:
            if not isinstance(current, dict) or key not in current:
                ok = False
                break
            current = current[key]
        if ok and current not in (None, "", [], {}):
            return current
    return None


def post_tokens(post: dict) -> set[str]:
    tokens = set()
    for key in ("id", "entityId", "shareUrn", "shareLinkedinUrl", "linkedinUrl"):
        tokens |= numeric_tokens(post.get(key))
    return tokens


def comment_tokens(comment: dict) -> set[str]:
    tokens = numeric_tokens(comment.get("postId"))
    tokens |= numeric_tokens(comment.get("linkedinUrl"))
    return tokens


def query_label(item: dict) -> str:
    query = item.get("query") or {}
    if isinstance(query, dict):
        return (
            query.get("search")
            or query.get("targetUrl")
            or query.get("post")
            or query.get("page")
            or "unknown"
        )
    text = clean_text(query)
    return text or "unknown"


def extract_post_text(post: dict) -> str:
    return combine_text(
        [
            post.get("text"),
            post.get("postText"),
            post.get("content"),
            post.get("description"),
            post.get("commentary"),
            post.get("title"),
        ]
    )


def extract_comment_text(comment: dict) -> str:
    return combine_text(
        [
            comment.get("text"),
            comment.get("comment"),
            comment.get("content"),
            comment.get("commentary"),
            nested_value(comment, ("commenter", "text")),
        ]
    )


def extract_author_name(item: dict) -> str | None:
    value = pick(
        item.get("authorName"),
        nested_value(item, ("author", "name")),
        nested_value(item, ("author", "fullName")),
        nested_value(item, ("actor", "name")),
        nested_value(item, ("profile", "name")),
        item.get("name"),
        item.get("author"),
    )
    text = clean_text(value)
    return text or None


def extract_author_line(item: dict) -> str | None:
    value = pick(
        item.get("authorHeadline"),
        item.get("headline"),
        item.get("occupation"),
        nested_value(item, ("author", "info")),
        nested_value(item, ("author", "headline")),
        nested_value(item, ("author", "occupation")),
        nested_value(item, ("actor", "position")),
        nested_value(item, ("profile", "headline")),
    )
    text = clean_text(value)
    return text or None


def extract_author_website_label(item: dict) -> str | None:
    value = pick(
        item.get("websiteLabel"),
        nested_value(item, ("author", "websiteLabel")),
        nested_value(item, ("profile", "websiteLabel")),
    )
    text = clean_text(value)
    return text or None


def extract_author_type(item: dict) -> str | None:
    value = pick(
        item.get("authorType"),
        nested_value(item, ("author", "type")),
        nested_value(item, ("actor", "type")),
        nested_value(item, ("profile", "type")),
    )
    text = clean_text(value).lower()
    return text or None


def speaker_perspective(text: str) -> str:
    if FIRST_PERSON_RE.search(text):
        return "first_person_self_report"
    if SECOND_PERSON_RE.search(text):
        return "second_person_advice"
    return "third_person_commentary"


def is_substantive_text(text: str) -> bool:
    normalized = clean_text(URL_RE.sub("", text))
    if len(normalized) < 50:
        return False
    return len(normalized.split()) >= 8


def query_anchor_match(text: str, label: str) -> bool:
    normalized = clean_text(label).lower()
    if not normalized or normalized == "unknown":
        return True
    if "http://" in normalized or "https://" in normalized:
        return True
    anchor_tokens = {
        token
        for token in QUERY_TOKEN_RE.findall(normalized)
        if token not in QUERY_STOPWORDS
    }
    if not anchor_tokens:
        return True
    text_tokens = set(QUERY_TOKEN_RE.findall(clean_text(text).lower()))
    matched_tokens = anchor_tokens & text_tokens
    specific_tokens = anchor_tokens - BROAD_QUERY_TOKENS
    if specific_tokens:
        return bool(specific_tokens & text_tokens)
    minimum_overlap = 3 if len(anchor_tokens) >= 3 else len(anchor_tokens)
    return len(matched_tokens) >= minimum_overlap


def is_market_relevant_surface(
    *,
    substantive_root_text: bool,
    request_signal: bool,
    pain_signal: bool,
    strategic_signal: bool,
    external_substantive_comment_count: int,
    promotional: bool,
    hiring: bool,
    ai_slop: bool,
) -> bool:
    if promotional or hiring or ai_slop or not substantive_root_text:
        return False
    return bool(
        request_signal
        or pain_signal
        or strategic_signal
        or external_substantive_comment_count > 0
    )


def classify_commercial_path(
    *,
    request_signal: bool,
    pain_signal: bool,
    root_operator_signal: bool,
    has_external_substantive_discussion: bool,
    visibility_only: bool,
    promotional: bool,
    hiring: bool,
    ai_slop: bool,
) -> str:
    if promotional or hiring or ai_slop or not has_external_substantive_discussion:
        return "discard"
    if visibility_only and not root_operator_signal:
        return "visibility_leverage"
    if request_signal or pain_signal or root_operator_signal:
        return "direct_buyer"
    return "visibility_leverage"


def choose_action_type(
    *,
    commercial_path: str,
    anchor_match: bool,
    business_surface: bool,
    request_signal: bool,
    author_business_role: bool,
    root_operator_signal: bool,
    external_substantive_comment_count: int,
) -> str:
    if commercial_path == "discard" or not anchor_match or not business_surface:
        return "discard"
    if not request_signal and not author_business_role and external_substantive_comment_count == 0:
        return "discard"
    if external_substantive_comment_count == 0 and not root_operator_signal:
        return "discard"
    return "engage_now"


def normalize_comment(comment: dict, post_author: str | None) -> dict:
    author = extract_author_name(comment)
    text = extract_comment_text(comment)
    actor_is_author = nested_value(comment, ("actor", "author"))
    if actor_is_author is not None:
        external = not bool(actor_is_author)
    else:
        external = bool(author and post_author and author.lower() != post_author.lower())
    substantive = is_substantive_text(text)
    return {
        "id": clean_text(pick(comment.get("id"), comment.get("entityId"))) or None,
        "author": author,
        "text": text,
        "isExternal": external,
        "isSubstantive": substantive,
    }


def failure_mode(flags: dict, external_comment_count: int) -> str:
    if flags["isPromotional"] or flags["isHiring"]:
        return "promo_or_hiring"
    if flags["isAiSlopLikely"]:
        return "ai_slop_or_low_substance"
    if flags["isVisibilityOnly"]:
        return "visibility_without_goodput"
    if external_comment_count == 0 and not flags["rootOperatorSignal"]:
        return "no_substantive_discussion"
    return "goodput_candidate"


def analyze_post(post: dict) -> dict:
    root_text = extract_post_text(post)
    substantive_root_text = is_substantive_text(root_text)
    author_name = extract_author_name(post)
    author_line = extract_author_line(post) or ""
    author_website_label = extract_author_website_label(post) or ""
    author_type = extract_author_type(post) or "unknown"
    perspective = speaker_perspective(root_text)

    request_signal = bool(REQUEST_RE.search(root_text))
    pain_signal = bool(PAIN_RE.search(root_text))
    strategic_signal = bool(STRATEGIC_RE.search(root_text))
    promotional = bool(PROMO_RE.search(root_text))
    hiring = bool(HIRING_RE.search(root_text))
    ai_slop = bool(AI_SLOP_RE.search(root_text))
    consultant_like = bool(CONSULTANT_RE.search(author_line))
    is_company_author = author_type == "company"
    business_context = bool(BUSINESS_CONTEXT_RE.search(root_text))
    author_business_role = bool(BUSINESS_ROLE_RE.search(author_line))
    # ponytail: blunt business-surface gate; widen only when real false negatives show up.
    business_surface = business_context or author_business_role or is_company_author
    seller_side_author = bool(
        consultant_like
        or SELLER_SIDE_RE.search(author_line)
        or CTA_RE.search(author_website_label)
    )
    visibility_only = (
        is_company_author
        or (
            seller_side_author
            and not request_signal
        )
        or (
            perspective == "second_person_advice"
            and not request_signal
            and not pain_signal
        )
        or (
            perspective == "second_person_advice"
            and consultant_like
            and not request_signal
            and not pain_signal
        )
        or (
            perspective == "third_person_commentary"
            and not request_signal
            and not pain_signal
        )
    )
    root_operator_signal = (
        business_surface
        and
        not is_company_author
        and not seller_side_author
        and substantive_root_text
        and (
            (perspective == "first_person_self_report" and (request_signal or pain_signal or strategic_signal))
            or request_signal
        )
    )
    credible_root_discussion = (
        root_operator_signal and not promotional and not hiring and not ai_slop
    )

    linked_comments = []
    external_substantive_comment_count = 0
    seen_keys = set()
    for comment in post.get("linkedComments") or []:
        normalized = normalize_comment(comment, author_name)
        key = normalized["id"] or normalized["text"][:120]
        if key in seen_keys:
            continue
        seen_keys.add(key)
        linked_comments.append(normalized)
        if normalized["isExternal"] and normalized["isSubstantive"]:
            external_substantive_comment_count += 1

    has_external_substantive_discussion = (
        external_substantive_comment_count > 0 or credible_root_discussion
    )
    market_relevant_surface = is_market_relevant_surface(
        substantive_root_text=substantive_root_text,
        request_signal=request_signal,
        pain_signal=pain_signal,
        strategic_signal=strategic_signal,
        external_substantive_comment_count=external_substantive_comment_count,
        promotional=promotional,
        hiring=hiring,
        ai_slop=ai_slop,
    )
    commercial_path = classify_commercial_path(
        request_signal=request_signal,
        pain_signal=pain_signal,
        root_operator_signal=root_operator_signal,
        has_external_substantive_discussion=has_external_substantive_discussion,
        visibility_only=visibility_only,
        promotional=promotional,
        hiring=hiring,
        ai_slop=ai_slop,
    )
    anchor_match = query_anchor_match(root_text, query_label(post))
    action_type = choose_action_type(
        commercial_path=commercial_path,
        anchor_match=anchor_match,
        business_surface=business_surface,
        request_signal=request_signal,
        author_business_role=author_business_role,
        root_operator_signal=root_operator_signal,
        external_substantive_comment_count=external_substantive_comment_count,
    )
    goodput_candidate = action_type == "engage_now"

    post["normalizedText"] = root_text
    post["matchedQuery"] = query_label(post)
    post["authorNameHint"] = author_name
    post["authorLineHint"] = author_line or None
    post["linkedComments"] = linked_comments
    post["analysis"] = {
        "speakerPerspectiveHint": perspective,
        "authorTypeHint": author_type,
        "sellerSideAuthor": seller_side_author,
        "businessContext": business_context,
        "authorBusinessRole": author_business_role,
        "businessSurface": business_surface,
        "marketRelevantSurface": market_relevant_surface,
        "queryAnchorMatch": anchor_match,
        "requestSignal": request_signal,
        "painSignal": pain_signal,
        "strategicSignal": strategic_signal,
        "isPromotional": promotional,
        "isHiring": hiring,
        "isAiSlopLikely": ai_slop,
        "isConsultantLike": consultant_like,
        "isCompanyAuthor": is_company_author,
        "isVisibilityOnly": commercial_path == "visibility_leverage",
        "rootOperatorSignal": root_operator_signal,
        "hasExternalSubstantiveDiscussion": has_external_substantive_discussion,
        "externalSubstantiveCommentCount": external_substantive_comment_count,
        "commercialClass": commercial_path,
        "actionType": action_type,
        "needsDeepening": False,
        "goodputCandidate": goodput_candidate,
        "primaryFailureMode": failure_mode(
            {
                "isPromotional": promotional,
                "isHiring": hiring,
                "isAiSlopLikely": ai_slop,
                "isVisibilityOnly": visibility_only,
                "rootOperatorSignal": root_operator_signal,
            },
            external_substantive_comment_count,
        ),
    }
    return post


def build_run_ledger(summary: dict, tuning: dict) -> dict:
    query_count = len(summary["queryCounts"])
    scraped_thread_count = summary["scrapedThreadCount"]
    raw_surface_count = summary["rawSurfaceCount"]
    market_relevant_surface_count = summary["marketRelevantSurfaceCount"]
    goodput_count = summary["goodputOpportunityCount"]
    external_discussion_count = summary["externalSubstantiveDiscussionCount"]
    visibility_only_count = summary["visibilityOnlyCount"]
    goodput_rate = round(goodput_count / scraped_thread_count, 3) if scraped_thread_count else 0.0
    return {
        "queryCount": query_count,
        "seedCount": 0,
        "rawSurfaceCount": raw_surface_count,
        "marketRelevantSurfaceCount": market_relevant_surface_count,
        "scrapedThreadCount": scraped_thread_count,
        "externalSubstantiveDiscussionCount": external_discussion_count,
        "goodputOpportunityCount": goodput_count,
        "postedEngagementCount": 0,
        "goodputRate": goodput_rate,
        "visibilityOnlyCount": visibility_only_count,
        "primaryFailureMode": tuning["primaryFailureMode"],
        "markdownRow": (
            "| YYYY-MM-DD | "
            f"{query_count} | 0 | {scraped_thread_count} | {external_discussion_count} | "
            f"{goodput_count} | 0 | {tuning['primaryFailureMode']} | replace with live notes |"
        ),
    }


def normalize(items: list[dict]) -> dict:
    posts = []
    comments = []
    other = []

    for item in items:
        item_type = item.get("type")
        if item_type == "post":
            posts.append(dict(item))
        elif item_type == "comment":
            comments.append(dict(item))
        else:
            other.append(dict(item))

    query_counts = Counter()
    type_counts = Counter()
    for item in items:
        type_counts[item.get("type") or "unknown"] += 1
        query_counts[query_label(item)] += 1

    indexed_posts = []
    for post in posts:
        post["linkedComments"] = []
        indexed_posts.append(
            {
                "post": post,
                "tokens": post_tokens(post),
                "comment_ids": set(str(x) for x in post.get("commentIds") or []),
            }
        )

    orphan_comments = []
    for comment in comments:
        linked = False
        c_tokens = comment_tokens(comment)
        comment_id = str(comment.get("id") or "")
        for entry in indexed_posts:
            if comment_id and comment_id in entry["comment_ids"]:
                entry["post"]["linkedComments"].append(comment)
                linked = True
                break
            if c_tokens and c_tokens & entry["tokens"]:
                entry["post"]["linkedComments"].append(comment)
                linked = True
                break
        if not linked:
            orphan_comments.append(comment)

    analyzed_posts = [analyze_post(post) for post in posts]
    failure_counts = Counter(
        post["analysis"]["primaryFailureMode"]
        for post in analyzed_posts
        if not post["analysis"]["goodputCandidate"]
    )

    summary = {
        "totalItems": len(items),
        "postCount": len(posts),
        "rawSurfaceCount": len(posts),
        "commentCount": len(comments),
        "otherCount": len(other),
        "typeCounts": dict(type_counts),
        "queryCounts": dict(query_counts),
        "scrapedThreadCount": len(analyzed_posts),
        "marketRelevantSurfaceCount": sum(
            1 for post in analyzed_posts if post["analysis"]["marketRelevantSurface"]
        ),
        "externalSubstantiveDiscussionCount": sum(
            1 for post in analyzed_posts if post["analysis"]["hasExternalSubstantiveDiscussion"]
        ),
        "goodputOpportunityCount": sum(
            1 for post in analyzed_posts if post["analysis"]["goodputCandidate"]
        ),
        "directBuyerCount": sum(
            1
            for post in analyzed_posts
            if post["analysis"]["commercialClass"] == "direct_buyer"
            and post["analysis"]["actionType"] == "engage_now"
        ),
        "visibilityLeverageCount": sum(
            1
            for post in analyzed_posts
            if post["analysis"]["commercialClass"] == "visibility_leverage"
            and post["analysis"]["actionType"] == "engage_now"
        ),
        "engageNowCount": sum(
            1 for post in analyzed_posts if post["analysis"]["actionType"] == "engage_now"
        ),
        "deepenNowCount": 0,
        "discardCount": sum(
            1 for post in analyzed_posts if post["analysis"]["actionType"] == "discard"
        ),
        "visibilityOnlyCount": sum(
            1
            for post in analyzed_posts
            if post["analysis"]["commercialClass"] == "visibility_leverage"
        ),
    }
    tuning = {
        "primaryFailureMode": (
            failure_counts.most_common(1)[0][0]
            if failure_counts
            else ("goodput_present" if summary["goodputOpportunityCount"] > 0 else "no_results")
        ),
        "stopLossTriggered": summary["goodputOpportunityCount"] == 0,
        "spendDecision": (
            "engage_and_track_replies"
            if summary["goodputOpportunityCount"] > 0
            else "retune_queries_or_author_filters"
        ),
    }

    return {
        "summary": summary,
        "tuning": tuning,
        "runLedger": build_run_ledger(summary, tuning),
        "posts": analyzed_posts,
        "orphanComments": orphan_comments,
        "otherItems": other,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Group Apify LinkedIn dataset items into posts plus goodput-oriented analysis."
    )
    parser.add_argument(
        "--input",
        help="Path to a JSON file containing dataset items. Reads stdin when omitted.",
    )
    args = parser.parse_args()

    items = load_items(args.input)
    print(json.dumps(normalize(items), indent=2))


if __name__ == "__main__":
    main()
