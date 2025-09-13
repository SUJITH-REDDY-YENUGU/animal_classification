from pydantic import BaseModel,Field
from typing import Annotated,Optional

class PredictionResponse(BaseModel):
        class_name: Annotated[str,Field(min_length=1)]
        confidence: Annotated[float,Field(ge=0,le=100)]
