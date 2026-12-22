import logging
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from src.config import LOG_LEVEL

from src.predict import predict_virus

logging.basicConfig(level=LOG_LEVEL.upper())
logger = logging.getLogger(__name__)

app = FastAPI(title='Mouse Viral Study API')


@app.get('/health')
def health_check():
	return {'status': 'ok'}


class PredictionRequest(BaseModel):
	med_1_ml: float = Field(..., ge=0)
	med_2_ml: float = Field(..., ge=0)


@app.post('/predict')
def predict(request: PredictionRequest):
	try:
		prediction = predict_virus(request.med_1_ml, request.med_2_ml)
		logger.info(
			f"Prediction made for med_1={request.med_1_ml}, med_2={request.med_2_ml} -> {int(prediction)}"
		)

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

	except Exception as e:
		logger.error(f"Prediction failed: {e}")
		raise HTTPException(
			status_code=500,
			detail="Internal server error during prediction"
		)
