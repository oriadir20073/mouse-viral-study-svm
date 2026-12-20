# ml-production-project

# Mouse Viral Study - SVM Classifier

A clean, modular Python machine learning project that predicts virus presence (`0` = No Virus, `1` = Virus Present) based on two medication dosages (`Med_1_mL`, `Med_2_mL`) using a Support Vector Machine (SVM) model.

## Project Structure

```text
├── data/
│   └── raw/
│       └── mouse_viral_study.csv
├── models/
│   └── svm_model.pkl
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── data_loader.py
│   ├── train.py
│   └── predict.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

1. Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .venv\Scripts\activate
   ```

2. Install the required dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

## Usage

### Train the Model
Trains the SVM classifier, evaluates accuracy on a test split, retrains on the full dataset if accuracy > 90%, and saves the model to `models/svm_model.pkl`:
```powershell
python -m src.train
```

### Run Predictions
Loads the saved model and predicts virus presence for new medication dosages via CLI arguments:
```powershell
python -m src.predict --med1 6.5 --med2 8.5
```