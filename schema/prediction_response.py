from pydantic import BaseModel, Field
from typing import Dict

class PredictionResponse(BaseModel):
    predicted_category: str = Field(
        ...,
        description='The predicted insurance Premium Category',
        examples=["High"]   # ✅ list
    )

    confidence: float = Field(
        ...,
        description='Model confidence score for the predicted class',
        examples=[0.834]   # ✅ list
    )

    class_probabilities: Dict[str, float] = Field(
        ...,
        description='Probability distribution across all classes',
        examples=[{"Low": 0.01, "Medium": 0.15, "High": 0.84}]  # ✅ list
    )