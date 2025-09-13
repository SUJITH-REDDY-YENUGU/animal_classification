import streamlit as st

st.title("📊 Dataset Information")

st.markdown("""
This model was trained on a custom dataset of 15 animal classes, collected from [Kaggle](https://www.kaggle.com/datasets/likhon148/animal-data?resource=download) and other open sources.

**Classes include**: Cat, Dog, Elephant, Lion, Tiger, Horse, Cow, Sheep, etc.

**Total Images**: ~10,000  
**Image Size**: Resized to 224x224  
**Split**: 80% training, 20% validation

Feel free to explore the dataset or contribute improvements!
"""
            

)