from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "raw" / "mouse_viral_study.csv"
MODEL_PATH = BASE_DIR / "models" / "svm_model.pkl"
TARGET_COL = "Virus Present"