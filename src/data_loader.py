import pandas as pd
from src.config import DATA_PATH, TARGET_COL

def load_data():
    df = pd.read_csv(DATA_PATH)
    X = df.drop(TARGET_COL, axis=1)
    y = df[TARGET_COL]
    return X, y