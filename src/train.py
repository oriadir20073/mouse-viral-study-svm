import joblib
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

from src.data_loader import load_data
from src.config import MODEL_PATH


def train_model():
    X, y = load_data()
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    svc_model = SVC(kernel="rbf", C=1000)
    svc_model.fit(X_train, y_train)
    y_pred = svc_model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print("Accuracy: ", accuracy)
    if accuracy > 0.90:
        svc_model.fit(X, y)
        joblib.dump(svc_model, MODEL_PATH)
        print("Model saved to:", MODEL_PATH)
        return svc_model
    print("Accuracy is too low, run again with different parameters ")
    return svc_model

if __name__ == "__main__":
    train_model()