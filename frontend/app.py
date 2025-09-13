import streamlit as st
st.set_page_config(page_title="Animal Image Classifier", layout="wide", page_icon="🫏")

st.title("Animal Classifier Model")

st.markdown("""
**Welcome to the Animal Classifier!**

This app helps you identify different animals from images with ease.

---

### How to Use:
- Navigate through the sidebar to explore the different features.
- **Prediction:** Upload your own animal images and see what the model predicts.
- **Example Images:** Check out some sample images to understand what kind of photos work best.
- **Dataset:** Learn about the data used to train the model.
- **Creator Info:** Find out more about who made this app.

---

Enjoy exploring and have fun classifying animals!
""")
