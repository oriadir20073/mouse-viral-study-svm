from fastapi.testclient import TestClient
import pytest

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


opt_1 = {"med_1_ml": 6.0}
opt_2 = {"med_1_ml": 6.0, "med_2_ml": -7.5}
opt_3 = {"med_1_ml": "abc", "med_2_ml": 7.5}


@pytest.mark.parametrize("payload", [opt_1, opt_2, opt_3])
def test_predict_invalid(payload):
	response = client.post('/predict', json=payload)
	assert response.status_code == 422
