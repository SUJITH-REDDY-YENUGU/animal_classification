import requests
import os
from dotenv import load_dotenv
from PIL import Image
import io

load_dotenv()
API_URL = os.getenv("API_URL", "http://backend:8000/predict")


def predict_image(image_file):
        files={"file":image_file}
        response=requests.post(API_URL,files=files)

        if response.status_code==200:
                return response.json()
        else:
                return{"error":response.text}