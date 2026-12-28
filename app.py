import streamlit as st

st.set_page_config(
    page_title="MTB Performance Coach",
    layout="wide"
)

st.title("🚵 MTB Performance Coach")

st.success("Application is running successfully!")

st.metric("FTP", "240 W")
st.metric("Weight", "85 kg")
st.metric("Power-to-Weight", "2.82 W/kg")
