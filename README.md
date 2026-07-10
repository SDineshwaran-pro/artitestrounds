# 🎤 AI Mock Interviewer

A free, offline, no-API mock interview bot covering both **Fresher** and
**Experienced** tracks. Questions live in local Python datasets; answers
are scored by a locally-fit TF-IDF model plus a keyword/completeness/
clarity/STAR rubric — **no LLM API, no cost, no internet required to run.**

## Interview types available

**Fresher** (pick a language):
- Java, C, Python — each combines ~20 hand-written concept questions with
  a template-based generator that produces dozens more parameterized
  output-prediction questions (different numbers/snippets each time), for
  ~68-75 questions per language today.

**Experienced** (pick a track):
- Data Engineer, Web Developer, SQL Developer, Full Stack Developer,
  Networking, Support Roles, CRM Developer, Angular, Node, Next.js,
  JavaScript, PHP.

**HR round** — 15 universal questions (strengths/weaknesses, salary
expectations, conflict handling, etc.) that get appended to any interview,
with a STAR-structure check applied since most are behavioral in nature.

### A note on volume
Getting to hundreds of genuinely distinct, high-quality hand-written
questions per language/track isn't realistic to hand-author without a lot
of repetitive filler. The template generators in `generators_fresher.py`
solve this properly: they produce real variation (different code
snippets, different correct answers) rather than reworded duplicates.
Widening a generator's parameter range (e.g. `loop_count`, `ptr_count`) in
`generate_java_questions()` / `generate_c_questions()` /
`generate_python_questions()` instantly adds more questions of the same
kind — that's the honest way to reach 300 if you want to push further.

## How the "model" works (no API, no cost)

- `questions.py` aggregates every dataset file into one queryable pool.
- `scorer.py` fits a `TfidfVectorizer` (scikit-learn) on every ideal
  answer across the whole dataset at startup — this is the free local
  stand-in for a trained judge model. Your answer is vectorized and
  compared via cosine similarity to the ideal answer for that question.
- Score is a weighted blend of:
  - **Semantic similarity** (TF-IDF cosine vs. ideal answer) — 40%
  - **Keyword coverage** (explicit technical terms expected) — 30%
  - **Completeness** (word count vs. expected minimum) — 15%
  - **Clarity** (filler-word penalty: um, uh, like, etc.) — 15%
  - Behavioral/HR questions also get a **STAR structure** check
    (Situation / Task / Action / Result cues).

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy free (Streamlit Community Cloud)

1. Push this folder to a GitHub repo.
2. [share.streamlit.io](https://share.streamlit.io) → New app → select repo,
   main file `app.py` → Deploy.

## Customize or extend the question banks

Add a new **experienced track**: open `questions_experienced_tracks.py`,
add a new key to `TRACKS` with a list of question dicts, same schema as
existing entries. It'll automatically show up in the track dropdown.

Add a new **fresher language**: open `generators_fresher.py`, add a
`<LANG>_CORE` list plus (optionally) a template generator function, then
wire it into `get_fresher_language_pool()`.

Add more **HR questions**: append to `HR_BANK` in `questions_hr.py`.

Every dict follows the same schema:
```python
{
    "id": "unique_id",
    "category": "Display category",
    "track": "Track/Language name",
    "level": "Fresher" | "Experienced" | "Any",
    "type": "technical" | "behavioral" | "hr",
    "question": "Your question text",
    "ideal_answer": "A strong reference answer covering the key points.",
    "keywords": ["term1", "term2", "term3"],
    "min_words": 20,
}
```

The scorer automatically re-fits on the whole aggregated dataset at
startup — no retraining step, no separate pipeline.

## Project structure

```
mock-interviewer/
├── app.py                            # Streamlit UI + interview flow
├── scorer.py                          # Local TF-IDF + rubric scoring engine
├── questions.py                        # Central aggregator (single import point)
├── questions_dataeng.py                 # Experienced -> Data Engineer bank
├── questions_experienced_tracks.py       # Experienced -> all other tracks
├── generators_fresher.py                 # Fresher -> Java/C/Python (curated + generated)
├── questions_hr.py                        # Universal HR round bank
├── requirements.txt
└── README.md
```

## Roadmap ideas

- Voice input (speech-to-text) for a more realistic interview feel
- Webcam-based eye-contact/engagement feedback (in progress — see below)
- Timed answers with a countdown
- Export report as PDF
- Track score history across sessions (SQLite) to show improvement over time

## About webcam-based "attitude" feedback

Face-landmark detection (e.g. MediaPipe FaceMesh, free/in-browser) can
give rough eye-contact and head-stillness signals with no server cost.
It's intentionally framed as engagement/eye-contact feedback rather than
"emotion" or "attitude" scoring — using facial expressions to judge
attitude or trustworthiness is a well-documented weak point of emotion-AI
in hiring contexts, so this tool won't claim more than the signal
actually supports.
