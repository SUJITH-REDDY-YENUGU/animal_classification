from .models import PredictionLog
from .database import SessionLocal

def log_prediction(image_name:str,predicted_class:str,confidence:float):
        db=SessionLocal()
        log=PredictionLog(
                image_name=image_name,
                predicted_class=predicted_class,
                confidence=0.80
        )

        db.add(log)
        db.commit()
        db.close()