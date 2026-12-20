import argparse
import joblib
import pandas as pd

from src.config import MODEL_PATH


def predict_virus(med_1, med_2):
    model = joblib.load(MODEL_PATH)
    input_data = pd.DataFrame([[med_1, med_2]], columns=["Med_1_mL", "Med_2_mL"])
    predictions = model.predict(input_data)
    return predictions[0]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--med1", type=float, required=True)
    parser.add_argument("--med2", type=float, required=True)
    args = parser.parse_args()
    result = predict_virus(args.med1, args.med2)
    print("Virus Present prediction:", result)









