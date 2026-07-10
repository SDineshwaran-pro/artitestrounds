"""
app.py — AI Mock Interviewer (Streamlit, no API, no cost)

Flow:
  1. Pick interview level (Fresher / Experienced), then track/language,
     plus how many technical + HR questions.
  2. Bot asks each question one at a time.
  3. You type your answer -> local TF-IDF + rubric scorer grades it instantly.
  4. At the end, get a full report: per-question scores + overall summary
     + weakest areas to focus on.
"""

import streamlit as st
import pandas as pd

from questions import LEVELS, FRESHER_LANGUAGES, EXPERIENCED_TRACKS, pool_size, build_interview_queue
from scorer import score_answer

st.set_page_config(page_title="AI Mock Interviewer", page_icon="🎤", layout="wide")

st.title("🎤 AI Mock Interviewer")
st.caption(
    "Free, local, no-API interview practice. Choose your level and track/language below. "
    "Answers are scored with TF-IDF semantic matching + a keyword/clarity/structure rubric — "
    "no LLM calls, no cost, works fully offline."
)

# ---------------------------------------------------------------------------
# Session state setup
# ---------------------------------------------------------------------------
if "queue" not in st.session_state:
    st.session_state.queue = []
    st.session_state.idx = 0
    st.session_state.history = []
    st.session_state.started = False

# ---------------------------------------------------------------------------
# Setup screen
# ---------------------------------------------------------------------------
if not st.session_state.started:
    level = st.radio("Interview level", LEVELS, horizontal=True)

    if level == "Fresher":
        track_or_language = st.selectbox(
            "Preferred programming language",
            FRESHER_LANGUAGES,
            help="Fresher-track questions focus on language fundamentals, syntax, and short code-output reasoning.",
        )
    else:
        track_or_language = st.selectbox(
            "Role / track",
            EXPERIENCED_TRACKS,
            help="Experienced-track questions focus on deeper concepts, design trade-offs, and real scenarios.",
        )

    available = pool_size(level, track_or_language)
    st.caption(f"📚 {available} technical questions available in this pool right now.")

    col1, col2 = st.columns(2)
    with col1:
        n_tech = st.slider("Number of technical questions", 1, min(available, 30), min(8, available))
    with col2:
        n_hr = st.slider("Number of HR round questions", 0, 15, 3)

    if st.button("Start Interview", type="primary", use_container_width=True):
        st.session_state.queue = build_interview_queue(level, track_or_language, n_tech, n_hr)
        st.session_state.idx = 0
        st.session_state.history = []
        st.session_state.started = True
        st.session_state.level = level
        st.session_state.track = track_or_language
        st.rerun()

# ---------------------------------------------------------------------------
# Interview in progress
# ---------------------------------------------------------------------------
elif st.session_state.idx < len(st.session_state.queue):
    q = st.session_state.queue[st.session_state.idx]
    total = len(st.session_state.queue)

    round_label = "🗣️ HR Round" if q["type"] == "hr" else f"🧠 {q['category']}"
    st.progress(st.session_state.idx / total, text=f"Question {st.session_state.idx + 1} of {total} — {round_label}")
    st.subheader(q["question"])

    answer_key = f"answer_{q['id']}_{st.session_state.idx}"
    answer = st.text_area("Your answer", key=answer_key, height=150,
                           placeholder="Type your answer as you would say it out loud...")

    c1, c2 = st.columns([1, 1])
    submit = c1.button("Submit Answer", type="primary", use_container_width=True)
    skip = c2.button("Skip", use_container_width=True)

    if submit:
        if not answer.strip():
            st.warning("Type an answer first, or hit Skip.")
        else:
            result = score_answer(q, answer)
            st.session_state.history.append({"question": q, "answer": answer, "result": result})

            st.markdown(f"### Score: {result['composite_score']} / 100  ·  Grade {result['grade_letter']}")
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Semantic match", f"{result['semantic_similarity']}%")
            m2.metric("Keyword coverage", f"{result['keyword_coverage_pct']}%")
            m3.metric("Completeness", f"{result['completeness_pct']}%")
            m4.metric("Clarity", f"{result['clarity_pct']}%")

            if "star_coverage_pct" in result:
                st.caption(f"STAR structure coverage: {result['star_coverage_pct']}%")

            st.write("**Feedback:**")
            for tip in result["feedback"]:
                st.info(tip)

            with st.expander("Model / reference answer"):
                st.write(q["ideal_answer"])

            if st.button("Next question ▶", type="primary"):
                st.session_state.idx += 1
                st.rerun()

    if skip:
        st.session_state.idx += 1
        st.rerun()

# ---------------------------------------------------------------------------
# Final report
# ---------------------------------------------------------------------------
else:
    st.header("📊 Interview Report")
    st.caption(f"{st.session_state.get('level', '')} · {st.session_state.get('track', '')}")

    if not st.session_state.history:
        st.info("No answers recorded — every question was skipped.")
    else:
        rows = []
        for h in st.session_state.history:
            rows.append({
                "Section": "HR" if h["question"]["type"] == "hr" else h["question"]["category"],
                "Question": h["question"]["question"][:60].replace("\n", " ") + "…",
                "Score": h["result"]["composite_score"],
                "Grade": h["result"]["grade_letter"],
            })
        df = pd.DataFrame(rows)

        overall = round(df["Score"].mean(), 1)
        st.metric("Overall Score", f"{overall} / 100")

        st.dataframe(df, use_container_width=True, hide_index=True)

        st.subheader("Average score by section")
        cat_avg = df.groupby("Section")["Score"].mean().sort_values()
        st.bar_chart(cat_avg)

        weakest = cat_avg.index[0] if len(cat_avg) else None
        if weakest:
            st.warning(f"Weakest area to focus your next prep session on: **{weakest}**")

        st.subheader("Detailed feedback per question")
        for h in st.session_state.history:
            label = "HR" if h["question"]["type"] == "hr" else h["question"]["category"]
            with st.expander(f"[{label}] {h['question']['question'][:70]} — {h['result']['composite_score']}/100"):
                st.write("**Your answer:**", h["answer"])
                for tip in h["result"]["feedback"]:
                    st.write("•", tip)

    if st.button("Restart Interview", type="primary"):
        st.session_state.started = False
        st.session_state.queue = []
        st.session_state.idx = 0
        st.session_state.history = []
        st.rerun()
