import streamlit as st
from utils import predict_image
from PIL import Image

st.title("Predict Animal Class")

uploaded_file=st.file_uploader("Upload an animal image",type=["jpg","jpeg","png"],accept_multiple_files=False,)

if uploaded_file:
        st.image(uploaded_file,caption="Upload Image")
        with st.spinner("classifying"):
                result=predict_image(uploaded_file)
        if "error" in result:
                st.error(f"Error : {result['error']}")
        else:
                st.success(f"Predicted class : {result['class_name']}")
                st.write(f"Confidence : {result.get('confidence','N/A')}")

