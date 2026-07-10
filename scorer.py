"""
scorer.py — Local, no-API answer scoring engine.

'Model' here means a scikit-learn TfidfVectorizer fit fresh on the
question bank's ideal answers each session — this is the free,
local stand-in for an LLM judge. No network calls, no API keys.

Composite score blends:
  1. Semantic similarity   (TF-IDF cosine vs. the ideal answer)   — 40%
  2. Keyword coverage       (explicit keyword list per question)   — 30%
  3. Completeness           (answer length vs. expected min_words) — 15%
  4. Clarity                (filler-word penalty)                  — 15%
  Behavioral questions additionally get a STAR-structure bonus/check.
"""

import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from questions import all_questions_for_training

FILLER_WORDS = [
    "um", "uh", "like", "you know", "sort of", "kind of", "basically",
    "actually", "literally", "i mean", "so yeah", "stuff", "things",
]

STAR_CUES = {
    "situation": ["when", "while", "during", "situation", "at the time", "previously"],
    "task": ["needed to", "had to", "responsible for", "task was", "goal was"],
    "action": ["i did", "i decided", "i built", "i implemented", "i created", "i led", "i used"],
    "result": ["result", "resulted", "as a result", "outcome", "improved", "reduced", "increased", "led to", "%", "percent"],
}


def _tokenize(text: str):
    return re.findall(r"[a-zA-Z][a-zA-Z\-]+", text.lower())


def _fit_vectorizer():
    """Fit TF-IDF on all ideal answers across every level/track/language —
    the 'training' step. Re-run automatically whenever the module loads."""
    corpus = [q["ideal_answer"] for q in all_questions_for_training()]
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    vectorizer.fit(corpus)
    return vectorizer


_VECTORIZER = _fit_vectorizer()


def semantic_similarity(user_answer: str, ideal_answer: str) -> float:
    if not user_answer.strip():
        return 0.0
    vecs = _VECTORIZER.transform([user_answer, ideal_answer])
    sim = cosine_similarity(vecs[0], vecs[1])[0][0]
    return round(float(sim) * 100, 1)


def keyword_coverage(user_answer: str, keywords: list):
    text = user_answer.lower()
    hit = [kw for kw in keywords if kw.lower() in text]
    missing = [kw for kw in keywords if kw.lower() not in text]
    pct = (len(hit) / len(keywords) * 100) if keywords else 100.0
    return round(pct, 1), hit, missing


def completeness_score(user_answer: str, min_words: int):
    words = len(_tokenize(user_answer))
    if words == 0:
        return 0.0, words
    ratio = min(words / max(min_words, 1), 1.5)
    score = min(ratio, 1.0) * 100
    # Mild penalty for wildly over-length rambling (>3x expected)
    if words > min_words * 3:
        score = max(score - 15, 50)
    return round(score, 1), words


def filler_word_count(user_answer: str):
    text = user_answer.lower()
    count = 0
    hits = []
    for filler in FILLER_WORDS:
        n = len(re.findall(r"\b" + re.escape(filler) + r"\b", text))
        if n:
            count += n
            hits.append((filler, n))
    return count, hits


def clarity_score(user_answer: str):
    words = max(len(_tokenize(user_answer)), 1)
    count, hits = filler_word_count(user_answer)
    ratio = count / words
    score = max(0.0, 100 - ratio * 400)  # each filler-heavy sentence costs a lot
    return round(score, 1), count, hits


def star_check(user_answer: str):
    text = user_answer.lower()
    found = {}
    for part, cues in STAR_CUES.items():
        found[part] = any(cue in text for cue in cues)
    covered = sum(found.values())
    pct = round(covered / len(STAR_CUES) * 100, 1)
    return pct, found


def score_answer(question: dict, user_answer: str):
    sem = semantic_similarity(user_answer, question["ideal_answer"])
    kw_pct, kw_hit, kw_missing = keyword_coverage(user_answer, question.get("keywords", []))
    comp_pct, word_count = completeness_score(user_answer, question.get("min_words", 20))
    clar_pct, filler_count, filler_hits = clarity_score(user_answer)

    weights = {"semantic": 0.40, "keyword": 0.30, "completeness": 0.15, "clarity": 0.15}
    composite = (
        sem * weights["semantic"]
        + kw_pct * weights["keyword"]
        + comp_pct * weights["completeness"]
        + clar_pct * weights["clarity"]
    )

    result = {
        "composite_score": round(composite, 1),
        "semantic_similarity": sem,
        "keyword_coverage_pct": kw_pct,
        "keywords_hit": kw_hit,
        "keywords_missing": kw_missing,
        "completeness_pct": comp_pct,
        "word_count": word_count,
        "expected_min_words": question.get("min_words", 20),
        "clarity_pct": clar_pct,
        "filler_word_count": filler_count,
        "filler_words_used": filler_hits,
    }

    if question.get("type") in ("behavioral", "hr"):
        star_pct, star_found = star_check(user_answer)
        result["star_coverage_pct"] = star_pct
        result["star_parts_found"] = star_found
        # blend a small STAR bonus into the composite for behavioral Qs
        result["composite_score"] = round(result["composite_score"] * 0.85 + star_pct * 0.15, 1)

    result["grade_letter"] = _to_letter(result["composite_score"])
    result["feedback"] = _build_feedback(question, result)
    return result


def _to_letter(pct):
    if pct >= 85:
        return "A"
    if pct >= 70:
        return "B"
    if pct >= 55:
        return "C"
    if pct >= 40:
        return "D"
    return "F"


def _build_feedback(question, result):
    tips = []
    if result["semantic_similarity"] < 40:
        tips.append("Your answer's content doesn't closely match the core concept expected — revisit the topic fundamentals.")
    if result["keywords_missing"]:
        shown = ", ".join(result["keywords_missing"][:5])
        tips.append(f"Consider mentioning: {shown}.")
    if result["word_count"] < result["expected_min_words"]:
        tips.append(f"Answer is a bit short ({result['word_count']} words) — aim for at least {result['expected_min_words']} to fully cover the topic.")
    if result["filler_word_count"] > 2:
        tips.append(f"Watch filler words (used {result['filler_word_count']}x) — they reduce perceived confidence and clarity.")
    if question.get("type") == "behavioral" and result.get("star_coverage_pct", 100) < 75:
        missing_parts = [k for k, v in result["star_parts_found"].items() if not v]
        if missing_parts:
            tips.append(f"Strengthen the STAR structure — missing: {', '.join(missing_parts)}.")
    if not tips:
        tips.append("Strong, well-rounded answer — good coverage, clarity, and structure.")
    return tips
