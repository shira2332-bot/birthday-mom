import streamlit as st
import random
import time

st.set_page_config(page_title="מזל טוב לאמא! 🎉", page_icon="🎂", layout="centered")

st.markdown(
    """
    <style>
      .big-title { font-size: 46px; font-weight: 900; text-align: center; margin-top: 10px; }
      .sub { font-size: 22px; text-align: center; opacity: 0.9; margin-bottom: 20px; }
      .emoji-rain { font-size: 34px; text-align: center; line-height: 1.3; }
      .center { display: flex; justify-content: center; }
    </style>
    """,
    unsafe_allow_html=True
)

if "stage" not in st.session_state:
    st.session_state.stage = "start"  # start / celebrate

if st.session_state.stage == "start":
    st.markdown('<div class="big-title">מזל טוב לאמא! 🎂💖</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub">לחצי על הכפתור להפתעה 🎁</div>', unsafe_allow_html=True)

    if st.button("מזל טוב! 🎉", use_container_width=True):
        st.session_state.stage = "celebrate"
        st.rerun()

else:
    st.markdown('<div class="big-title">מזל טוב אמא ! 🥰</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub">שתהיה לך שנה שמחה, בריאה ומלאה באהבה 💖</div>', unsafe_allow_html=True)

    # "גשם" בלונים ומתנות
    placeholder = st.empty()
    for _ in range(20):
        line = " ".join(random.choice(["🎈", "🎁", "🎉", "🎂", "💐", "✨", "❤️"]) for _ in range(14))
        placeholder.markdown(f'<div class="emoji-rain">{line}</div>', unsafe_allow_html=True)
        time.sleep(0.08)

    st.balloons()

    col1, col2 = st.columns(2)
    with col1:
        if st.button("עוד פעם! 🔁", use_container_width=True):
            st.session_state.stage = "celebrate"
            st.rerun()
    with col2:
        if st.button("חזרה להתחלה", use_container_width=True):
            st.session_state.stage = "start"
            st.rerun()