import streamlit as st

st.title("📸 Simple Camera App")

# Streamlit's built-in camera input
img = st.camera_input("Take a picture")

if img:
    st.image(img)
