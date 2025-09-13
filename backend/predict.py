import os
import io
import torch
import torch.nn.functional as F
from torchvision import transforms, models
from torchvision.transforms import InterpolationMode
from PIL import Image
from dotenv import load_dotenv

# Load environment variables from project root
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
env_path = os.path.join(project_root, ".env")

if not os.path.isfile(env_path):
    raise FileNotFoundError(f".env file not found at: {env_path}")

load_dotenv(dotenv_path=env_path)

# Get and resolve model path
raw_path = os.getenv("MODEL_PATH")
if raw_path is None:
    raise ValueError("MODEL_PATH not found in .env file")

MODEL_PATH = os.path.abspath(os.path.join(project_root, raw_path))
print("Resolved MODEL_PATH:", MODEL_PATH)

if not os.path.isfile(MODEL_PATH):
    raise FileNotFoundError(f"Model file not found at: {MODEL_PATH}")

# Load model with correct classifier shape
def load_model():
    model = models.mobilenet_v2(weights=None)
    model.classifier[1] = torch.nn.Linear(in_features=1280, out_features=15)
    state_dict = torch.load(MODEL_PATH, map_location="cpu", weights_only=True)
    model.load_state_dict(state_dict)
    model.eval()
    return model

# Load once at startup
model = load_model()

# Image preprocessing pipeline
transform = transforms.Compose([
    transforms.Resize(232, interpolation=InterpolationMode.BILINEAR),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406],
                         std=[0.229, 0.224, 0.225])
])

# Class labels
classnames = [
    'Bear', 'Bird', 'Cat', 'Cow', 'Deer', 'Dog', 'Dolphin',
    'Elephant', 'Giraffe', 'Horse', 'Kangaroo', 'Lion',
    'Panda', 'Tiger', 'Zebra'
]

# Prediction function
def predict_image(file_bytes: bytes) -> dict:
    image = Image.open(io.BytesIO(file_bytes)).convert("RGB")
    input_tensor = transform(image).unsqueeze(0)

    with torch.inference_mode():
        outputs = model(input_tensor)
        probabilities = F.softmax(outputs, dim=1)
        predicted_index = torch.argmax(probabilities, dim=1).item()
        confidence = round(probabilities[0][predicted_index].item() * 100, 2)

        class_name = classnames[predicted_index] if predicted_index < len(classnames) else "Unknown"

        return {
            "class_name": class_name,
            "confidence": confidence
        }
    