import os
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sqlalchemy.orm import Session
from models.domain import IrisRecord

MODEL_PATH = "saved_models/iris_model.joblib"

class IrisMLModel:
    def __init__(self):
        self.model = None
        self.load_model()

    def load_model(self):
        if os.path.exists(MODEL_PATH):
            self.model = joblib.load(MODEL_PATH)
        else:
            self.model = None

    def train(self, db: Session):
        # Fetch all records from the database
        records = db.query(IrisRecord).all()
        if len(records) < 10:  # Minimum data requirement
            return False, "Not enough data to train (minimum 10 records required)."

        # Convert to DataFrame
        data = [
            {
                "sepal_length": r.sepal_length,
                "sepal_width": r.sepal_width,
                "petal_length": r.petal_length,
                "petal_width": r.petal_width,
                "species": r.species,
            }
            for r in records
        ]
        df = pd.DataFrame(data)

        X = df.drop("species", axis=1)
        y = df["species"]

        # Train model
        model = RandomForestClassifier(n_estimators=100)
        model.fit(X, y)

        # Save model
        joblib.dump(model, MODEL_PATH)
        self.model = model
        return True, "Model trained successfully."

    def predict(self, sepal_length, sepal_width, petal_length, petal_width):
        if self.model is None:
            return None, "Model not trained yet."

        input_data = pd.DataFrame(
            [[sepal_length, sepal_width, petal_length, petal_width]],
            columns=["sepal_length", "sepal_width", "petal_length", "petal_width"],
        )
        prediction = self.model.predict(input_data)[0]
        probability = max(self.model.predict_proba(input_data)[0])

        return prediction, float(probability)

# Global model instance
ml_model = IrisMLModel()
