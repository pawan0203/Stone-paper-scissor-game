
import streamlit as st
import random

st.set_page_config(page_title="Stone • Paper • Scissors", page_icon="✂️", layout="centered")

st.title("🪨📄✂️ Stone • Paper • Scissors")

CHOICES = ["Stone", "Paper", "Scissor"]
RULES = {
    ("Stone", "Scissor"): "Stone smashes Scissor",
    ("Paper", "Stone"): "Paper wraps Stone",
    ("Scissor", "Paper"): "Scissor cuts Paper",
}

if "you" not in st.session_state:
    st.session_state.you = 0
if "comp" not in st.session_state:
    st.session_state.comp = 0
if "history" not in st.session_state:
    st.session_state.history = []

with st.sidebar:
    st.header("Scoreboard")
    st.metric("You", st.session_state.you)
    st.metric("Computer", st.session_state.comp)
    if st.button("Reset Scores"):
        st.session_state.you = 0
        st.session_state.comp = 0
        st.session_state.history = []
        st.experimental_rerun()

col1, col2, col3 = st.columns(3)
user_choice = None
with col1:
    if st.button("🪨 Stone"):
        user_choice = "Stone"
with col2:
    if st.button("📄 Paper"):
        user_choice = "Paper"
with col3:
    if st.button("✂️ Scissor"):
        user_choice = "Scissor"

if user_choice:
    comp_choice = random.choice(CHOICES)
    st.write(f"**You chose:** {user_choice}")
    st.write(f"**Computer chose:** {comp_choice}")

    if user_choice == comp_choice:
        st.info("It's a Draw 🤝")
        outcome = "Draw"
    elif (user_choice, comp_choice) in RULES:
        st.success(f"You Win 🎉 — {RULES[(user_choice, comp_choice)]}")
        st.session_state.you += 1
        outcome = "You Win"
    else:
        st.error(f"Computer Wins 💻 — {RULES[(comp_choice, user_choice)]}")
        st.session_state.comp += 1
        outcome = "Computer Wins"

    st.session_state.history.append(
        {"you": user_choice, "computer": comp_choice, "result": outcome}
    )

if st.session_state.history:
    st.subheader("Recent Rounds")
    st.table(st.session_state.history[-10:])

st.caption("Tip: Stone beats Scissor • Paper beats Stone • Scissor beats Paper")
