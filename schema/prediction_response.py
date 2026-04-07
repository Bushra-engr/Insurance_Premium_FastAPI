from pydantic import Field,BaseModel
from typing import Dict

class PredictionResponse(BaseModel):
    predicted_category:str=Field(
        ...,
        description='The predicted category for insurance premium',
        exmaple='high'
    )
    confidence:float=Field(
        ...,
        description="Model's Confidence score for the predicted_class (Range 0 to 1)"
        ,example='0.9'
    )
    class_probabilities:Dict[str,float]=Field(
        ...,
        description="Probability distribution accross all probabilties classes",
        example={
            'Low':0.01,
            'Medium':0.14,
            'High':0.84
        }
    )  