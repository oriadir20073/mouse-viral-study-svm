# Mouse Viral Study — SVM Classification API

![CI](https://github.com/oriadir20073/mouse-viral-study-svm/actions/workflows/ci.yml/badge.svg)

End-to-end machine learning project that predicts the presence of a virus based on two medication dosages (`med_1_ml`,
`med_2_ml`), built with a modular Python structure, FastAPI, Pydantic validation, structured logging, and Docker.

## Project Structure

```text
ml-production-project/
├── data/               # Dataset
├── models/             # Trained SVM model artifact
├── src/
│   ├── config.py       # Paths and configuration
│   ├── data_loader.py  # Data loading utilities
│   ├── train.py        # Model training script
│   ├── predict.py      # Inference logic & CLI
│   └── api.py          # FastAPI server with Pydantic validation & logging
├── Dockerfile
└── requirements.txt
```

## Setup & Local Usage

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Train the model:**
   ```bash
   python -m src.train
   ```

3. **Run the FastAPI server:**
   ```bash
   uvicorn src.api:app --reload
   ```
   Interactive API docs (Swagger UI) will be available at: `http://127.0.0.1:8000/docs`

## Running with Docker

1. **Build the image:**
   ```bash
   docker build -t mouse-viral-api .
   ```

2. **Run the container:**
   ```bash
   docker run -p 8000:8000 mouse-viral-api
   ```

## API Endpoints

* `GET /health` — Health check (`{"status": "ok"}`).
* `POST /predict` — Predicts virus presence from medication dosages (both values must be `>= 0`).

**Example Request:**

```json
{
  "med_1_ml": 6.0,
  "med_2_ml": 7.0
}
```

**Example Response:**

```json
{
  "value": 0,
  "message": "Virus Present prediction is Negative"
}
```

## Running Tests

Automated API tests are written with `pytest` and run automatically on every push via GitHub Actions.

To run the test suite locally:

```bash
python -m pytest