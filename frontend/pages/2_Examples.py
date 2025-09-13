import streamlit as st
from PIL import Image
import os

st.title("Example Animal Images")

example_dir="pages/example_images"
classes=sorted(os.listdir(example_dir))
selected_class=st.selectbox("Choose a class",classes)
images=os.listdir(os.path.join(example_dir,selected_class))
for img_name in images:
        img_path=os.path.join(example_dir,selected_class,img_name)
        st.image(Image.open(img_path),caption=img_name)
        