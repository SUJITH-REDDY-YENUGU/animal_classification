from sqlalchemy import Column,Integer,String,Float,DateTime
from datetime import datetime
from backend.db.database import Base

class PredictionLog(Base):
        __tablename__="prediction_logs"

        id=Column(Integer,primary_key=True,index=True)
        image_name=Column(String,nullable=True)
        predicted_class=Column(String)
        confidence=Column(Float)
        timestamp=Column(DateTime,default=datetime.now)
        