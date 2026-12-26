import streamlit as st

from config import APP_NAME

st.set_page_config(
    page_title=APP_NAME,
    page_icon="🌱",
    layout="wide"
)

st.title("🌱 AgriSphere AI")

st.subheader(
    "Smart Agriculture Intelligence Platform"
)

st.write(
    "Welcome to AgriSphere AI. "
    "Our platform uses AI, ML, Satellite "
    "Imagery and GIS for smart agriculture."
)

st.success("Project setup completed!")