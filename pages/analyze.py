import streamlit as st

with open("frontend/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.markdown("<div class='card'>", unsafe_allow_html=True)
st.markdown("<div class='title'>Analyze Customer Message</div>", unsafe_allow_html=True)

msg = st.text_area("Enter customer review")

if st.button("Analyze"):
    st.success("😊 Positive Sentiment")

st.markdown("</div>", unsafe_allow_html=True)