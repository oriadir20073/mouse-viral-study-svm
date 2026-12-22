from dotenv import load_dotenv
import os
from pathlib import Path

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "raw" / "mouse_viral_study.csv"
MODEL_PATH = Path(os.getenv("MODEL_PATH", BASE_DIR / "models" / "svm_model.pkl"))
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
TARGET_COL = "Virus Present"