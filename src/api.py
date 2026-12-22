from fastapi import FastAPI
from pydantic import BaseModel, Field

from src.predict import predict_virus
app = FastAPI(title= 'Mouse Viral Study API')

@app.get('/health')
def health_check():
    return {'status': 'ok'}

class PredictionRequest(BaseModel):
    med_1_ml: float = Field(..., ge=0)
    med_2_ml: float = Field(..., ge=0)

@app.post('/predict')
def predict(request: PredictionRequest):
    prediction = predict_virus(request.med_1_ml, request.med_2_ml)
    if prediction == 0:
        return {
            "value": int(prediction),
            "message": "Virus Present prediction is Negative"
                }
    else:
        return {
            "value": int(prediction),
            "message": "Virus Present prediction is Positive"
        }

