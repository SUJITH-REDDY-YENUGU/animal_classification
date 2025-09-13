from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from .predict import predict_image
from .schemas import PredictionResponse
from .db.crud import log_prediction
# from fastapi import FastAPI
from contextlib import asynccontextmanager
from backend.db.models import Base
from backend.db.database import engine
app = FastAPI()


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Creating tables if they don't exist...")
    Base.metadata.create_all(bind=engine)
    print("Tables are ready.")
    yield  # Startup complete, app is now running

app = FastAPI(lifespan=lifespan)

# Your routes go below

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.post("/predict", response_model=PredictionResponse)
async def predict(file: UploadFile = File(...)):
    image_bytes = await file.read()
    raw_result = predict_image(image_bytes)

    # Log prediction using raw_result
    log_prediction(
        image_name=file.filename,
        predicted_class=raw_result["class_name"],
        confidence=raw_result["confidence"]
    )

    # Return only the expected fields
    return {
        "class_name": raw_result["class_name"],
        "confidence": raw_result["confidence"]
    }