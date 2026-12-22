from fastapi.testclient import TestClient
from src.api import app

client = TestClient(app)


def test_health():
	response = client.get('/health')
	assert response.status_code == 200
	assert response.json() == {'status': 'ok'}


def test_predict_valid():
	response = client.post('/predict', json={"med_1_ml": 6.0, "med_2_ml": 7.5})
	assert response.status_code == 200
	data = response.json()
	assert "value" in data
	assert data["value"] in (0, 1)

def test_predict_invalid():
	response = client.post('/predict', json={"med_1_ml": 6.0})
	assert response.status_code == 422
