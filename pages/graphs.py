import streamlit as st
import matplotlib.pyplot as plt

with open("frontend/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.markdown("<div class='card'>", unsafe_allow_html=True)
st.markdown("<div class='title'>Sentiment Graphs</div>", unsafe_allow_html=True)

labels = ["Positive", "Negative", "Neutral"]
values = [200, 150, 150]

fig, ax = plt.subplots()
ax.bar(labels, values)
st.pyplot(fig)

st.markdown("</div>", unsafe_allow_html=True)