import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib
from app.ml.feature_engineering import add_features
from app.ml.preprocess import preprocess_findings
import os

MODEL_PATH = "app/data/ml/model.pkl"

os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)

def train_model(findings):
    df = preprocess_findings(findings)
    df = add_features(df)

    X = df[["severity_numeric", "is_public", "is_cloudtrail_disabled",
            "is_iam_privilege_risk", "text_length"]]

    y = df["severity_numeric"]

    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=8,
        random_state=42
    )

    model.fit(X, y)
    joblib.dump(model, MODEL_PATH)

    return {"status": "model_trained", "samples": len(df)}
