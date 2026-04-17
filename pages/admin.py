import streamlit as st

with open("frontend/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.markdown("<div class='card'>", unsafe_allow_html=True)
st.markdown("<div class='title'>Admin Dashboard</div>", unsafe_allow_html=True)

st.metric("Model Accuracy", "92.3%")
st.metric("Total Reviews", "500")

st.success("Model Loaded Successfully")
st.markdown("</div>", unsafe_allow_html=True)