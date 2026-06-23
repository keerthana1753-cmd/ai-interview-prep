# app.py
# ─────────────────────────────────────────────────────────────────────────────
# MAIN APPLICATION FILE — run this with:  streamlit run app.py
#
# This file wires together the UI (Streamlit), the questions (questions.py),
# and the save/score logic (utils.py).
# ─────────────────────────────────────────────────────────────────────────────

import streamlit as st
from questions import get_roles, get_questions
from utils import save_answers_to_csv, score_answer, get_completion_stats


# ══════════════════════════════════════════════════════════════════════════════
#  PAGE CONFIGURATION  (must be the very first Streamlit call)
# ══════════════════════════════════════════════════════════════════════════════

st.set_page_config(
    page_title="AI Interview Prep Assistant",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ══════════════════════════════════════════════════════════════════════════════
#  CUSTOM CSS  — gives the app its polished, modern look
# ══════════════════════════════════════════════════════════════════════════════

st.markdown("""
<style>
/* ── Google Fonts ──────────────────────────────────────────────────────── */
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@300;400;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

/* ── Root Variables ────────────────────────────────────────────────────── */
:root {
    --bg-dark:      #0d1117;
    --bg-card:      #161b22;
    --bg-input:     #1c2128;
    --accent:       #58a6ff;
    --accent-glow:  rgba(88, 166, 255, 0.15);
    --accent2:      #3fb950;
    --warn:         #f0883e;
    --danger:       #f85149;
    --border:       rgba(48, 54, 61, 0.8);
    --text-primary: #e6edf3;
    --text-muted:   #7d8590;
    --radius:       12px;
}

/* ── Base ──────────────────────────────────────────────────────────────── */
html, body, [class*="css"] {
    font-family: 'Sora', sans-serif !important;
    background-color: var(--bg-dark) !important;
    color: var(--text-primary) !important;
}

.main .block-container {
    padding: 2rem 3rem 4rem 3rem;
    max-width: 960px;
}

/* ── Header Banner ─────────────────────────────────────────────────────── */
.hero-banner {
    background: linear-gradient(135deg, #0d1117 0%, #161b22 40%, #0d1117 100%);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 2.5rem 2.5rem 2rem 2.5rem;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
}
.hero-banner::before {
    content: '';
    position: absolute;
    top: -60px; left: -60px;
    width: 250px; height: 250px;
    background: radial-gradient(circle, rgba(88,166,255,0.12) 0%, transparent 70%);
    pointer-events: none;
}
.hero-title {
    font-size: 2rem;
    font-weight: 700;
    background: linear-gradient(90deg, #58a6ff, #79c0ff, #3fb950);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 0 0 0.4rem 0;
    line-height: 1.2;
}
.hero-sub {
    color: var(--text-muted);
    font-size: 0.95rem;
    font-weight: 300;
    margin: 0;
}

/* ── Metric Cards ──────────────────────────────────────────────────────── */
.metric-row {
    display: flex;
    gap: 1rem;
    margin-bottom: 1.5rem;
    flex-wrap: wrap;
}
.metric-card {
    flex: 1;
    min-width: 120px;
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 1rem 1.2rem;
    text-align: center;
}
.metric-value {
    font-size: 1.8rem;
    font-weight: 700;
    color: var(--accent);
    font-family: 'JetBrains Mono', monospace;
    line-height: 1;
    margin-bottom: 0.25rem;
}
.metric-label {
    font-size: 0.75rem;
    color: var(--text-muted);
    text-transform: uppercase;
    letter-spacing: 0.08em;
}

/* ── Question Cards ────────────────────────────────────────────────────── */
.q-card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 1.4rem 1.6rem 0.6rem 1.6rem;
    margin-bottom: 1.4rem;
    transition: border-color 0.2s;
}
.q-card:hover { border-color: rgba(88,166,255,0.35); }

.q-header {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    margin-bottom: 0.8rem;
}
.q-number {
    background: var(--accent-glow);
    color: var(--accent);
    border: 1px solid rgba(88,166,255,0.3);
    border-radius: 6px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.75rem;
    font-weight: 500;
    padding: 2px 8px;
    white-space: nowrap;
}
.q-text {
    font-size: 1rem;
    font-weight: 600;
    color: var(--text-primary);
    line-height: 1.45;
}

/* ── Score Pill ────────────────────────────────────────────────────────── */
.score-pill {
    display: inline-block;
    border-radius: 20px;
    padding: 3px 12px;
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.04em;
    margin-top: 0.5rem;
    margin-bottom: 0.8rem;
}

/* ── Text Areas ────────────────────────────────────────────────────────── */
textarea {
    background: var(--bg-input) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    color: var(--text-primary) !important;
    font-family: 'Sora', sans-serif !important;
    font-size: 0.9rem !important;
    resize: vertical !important;
}
textarea:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px var(--accent-glow) !important;
}

/* ── Submit Button ─────────────────────────────────────────────────────── */
div[data-testid="stButton"] > button {
    background: linear-gradient(135deg, #1f6feb, #388bfd) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.65rem 2.5rem !important;
    font-family: 'Sora', sans-serif !important;
    font-weight: 600 !important;
    font-size: 1rem !important;
    cursor: pointer !important;
    transition: opacity 0.2s, transform 0.1s !important;
    width: 100% !important;
}
div[data-testid="stButton"] > button:hover {
    opacity: 0.88 !important;
    transform: translateY(-1px) !important;
}

/* ── Selectbox ─────────────────────────────────────────────────────────── */
[data-baseweb="select"] > div {
    background: var(--bg-input) !important;
    border-color: var(--border) !important;
    border-radius: 8px !important;
    color: var(--text-primary) !important;
}

/* ── Sidebar ───────────────────────────────────────────────────────────── */
[data-testid="stSidebar"] {
    background: var(--bg-card) !important;
    border-right: 1px solid var(--border) !important;
}
[data-testid="stSidebar"] * { color: var(--text-primary) !important; }

/* ── Progress Bar ──────────────────────────────────────────────────────── */
[data-testid="stProgress"] > div > div {
    background: linear-gradient(90deg, #58a6ff, #3fb950) !important;
    border-radius: 4px !important;
}

/* ── Success / Info Boxes ──────────────────────────────────────────────── */
[data-testid="stAlert"] {
    border-radius: var(--radius) !important;
    border: 1px solid var(--border) !important;
}

/* ── Divider ───────────────────────────────────────────────────────────── */
hr { border-color: var(--border) !important; }
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
#  SESSION STATE  — persists data as the user interacts with the page
# ══════════════════════════════════════════════════════════════════════════════

# session_state works like a dictionary that survives page re-runs.
if "answers" not in st.session_state:
    st.session_state.answers = {}       # { "role_questionText": answer_string }

if "submitted" not in st.session_state:
    st.session_state.submitted = False  # Tracks whether the form was submitted

if "saved_role" not in st.session_state:
    st.session_state.saved_role = None  # Which role was last saved


# ══════════════════════════════════════════════════════════════════════════════
#  SIDEBAR
# ══════════════════════════════════════════════════════════════════════════════

with st.sidebar:
    st.markdown("## 🎯 Interview Prep")
    st.markdown("---")

    st.markdown("""
    **How to use this tool:**
    1. Pick your target role
    2. Read each question carefully
    3. Type your answer in the box
    4. Hit **Save Answers** when done
    5. Review your saved CSV file
    """)

    st.markdown("---")
    st.markdown("**💡 Pro Tips**")
    st.caption("• Use the STAR method (Situation, Task, Action, Result) for behavioral questions.")
    st.caption("• Aim for 80+ words per answer to score 'Strong'.")
    st.caption("• Practice out loud after writing.")
    st.caption("• Revisit weak answers and rewrite them.")

    st.markdown("---")
    st.caption("Built with Python & Streamlit")


# ══════════════════════════════════════════════════════════════════════════════
#  HERO BANNER
# ══════════════════════════════════════════════════════════════════════════════

st.markdown("""
<div class="hero-banner">
    <p class="hero-title">🎯 AI Interview Prep Assistant</p>
    <p class="hero-sub">
        Practice your answers, track your progress, and walk into every interview with confidence.
    </p>
</div>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
#  ROLE SELECTION
# ══════════════════════════════════════════════════════════════════════════════

roles = get_roles()

col_select, col_spacer = st.columns([2, 3])
with col_select:
    selected_role = st.selectbox(
        "🏢  Select your target role",
        options=roles,
        help="Choose the job role you are preparing for.",
    )

questions = get_questions(selected_role)

# ── Metric row ──────────────────────────────────────────────────────────────

current_answers = [
    st.session_state.answers.get(f"{selected_role}_{q}", "")
    for q in questions
]
stats = get_completion_stats(current_answers)

st.markdown(f"""
<div class="metric-row">
    <div class="metric-card">
        <div class="metric-value">{stats['total']}</div>
        <div class="metric-label">Total Questions</div>
    </div>
    <div class="metric-card">
        <div class="metric-value" style="color: #3fb950;">{stats['answered']}</div>
        <div class="metric-label">Answered</div>
    </div>
    <div class="metric-card">
        <div class="metric-value" style="color: #f85149;">{stats['unanswered']}</div>
        <div class="metric-label">Remaining</div>
    </div>
    <div class="metric-card">
        <div class="metric-value">{stats['pct']}%</div>
        <div class="metric-label">Complete</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Progress bar ────────────────────────────────────────────────────────────
st.progress(stats["pct"] / 100)
st.markdown("<br>", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
#  QUESTION CARDS
# ══════════════════════════════════════════════════════════════════════════════

st.markdown(f"### 📋 {selected_role} — Practice Questions")
st.markdown("---")

for i, question in enumerate(questions):
    key = f"{selected_role}_{question}"   # Unique key per role+question combo

    # Get existing answer (if user already typed one)
    existing_answer = st.session_state.answers.get(key, "")

    # ── Question card header ──────────────────────────────────────────────
    st.markdown(f"""
    <div class="q-card">
        <div class="q-header">
            <span class="q-number">Q{i+1:02d}</span>
            <span class="q-text">{question}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Answer text area ──────────────────────────────────────────────────
    answer = st.text_area(
        label=f"Your answer to question {i+1}",   # Accessible label (hidden visually)
        value=existing_answer,
        height=140,
        placeholder="Type your answer here... Use the STAR method for behavioural questions.",
        key=f"textarea_{key}",
        label_visibility="collapsed",             # Hides label but keeps it accessible
    )

    # Store answer in session state every time the user types
    st.session_state.answers[key] = answer

    # ── Live score pill ───────────────────────────────────────────────────
    if answer.strip():
        info = score_answer(answer)
        pill_bg = info["color"] + "22"   # Low-opacity background
        st.markdown(
            f'<span class="score-pill" style="background:{pill_bg}; color:{info["color"]}; border:1px solid {info["color"]}44;">'
            f'  {info["level"]} · {info["words"]} words — {info["tip"]}'
            f'</span>',
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
#  SUBMIT / SAVE BUTTON
# ══════════════════════════════════════════════════════════════════════════════

st.markdown("---")
st.markdown("### 💾 Save Your Session")

save_col, _ = st.columns([1, 2])

with save_col:
    if st.button("✅  Save All Answers to CSV"):
        # Collect final answers in question order
        final_answers = [
            st.session_state.answers.get(f"{selected_role}_{q}", "")
            for q in questions
        ]

        # Check if at least one answer was given
        if not any(a.strip() for a in final_answers):
            st.warning("⚠️  Please answer at least one question before saving.")
        else:
            saved_path = save_answers_to_csv(selected_role, questions, final_answers)
            st.session_state.submitted = True
            st.session_state.saved_role = selected_role
            st.success(f"🎉  Answers saved! File: `{saved_path}`")

# ── Post-submit celebration ──────────────────────────────────────────────────
if st.session_state.submitted and st.session_state.saved_role == selected_role:
    answered_count = sum(
        1 for q in questions
        if st.session_state.answers.get(f"{selected_role}_{q}", "").strip()
    )
    total = len(questions)

    st.info(
        f"📊  **Session Summary** — You answered **{answered_count}/{total}** questions "
        f"for **{selected_role}**. "
        f"Open `interview_answers.csv` in Excel or Google Sheets to review your answers."
    )

    if answered_count == total:
        st.balloons()


# ══════════════════════════════════════════════════════════════════════════════
#  FOOTER
# ══════════════════════════════════════════════════════════════════════════════

st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align:center; color:#7d8590; font-size:0.8rem;'>"
    "AI Interview Prep Assistant · Built with Python & Streamlit"
    "</p>",
    unsafe_allow_html=True,
)
