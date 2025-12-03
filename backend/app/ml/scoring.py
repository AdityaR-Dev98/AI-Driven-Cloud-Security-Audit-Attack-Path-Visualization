import joblib
from app.ml.preprocess import preprocess_findings
from app.ml.feature_engineering import add_features

MODEL_PATH = "app/data/ml/model.pkl"

def score_findings(findings):

    model = joblib.load(MODEL_PATH)

    df = preprocess_findings(findings)
    df = add_features(df)

    X = df[["severity_numeric", "is_public", "is_cloudtrail_disabled",
            "is_iam_privilege_risk", "text_length"]]

    preds = model.predict_proba(X)

    # assume prob for highest class = risk score
    risk_scores = preds[:, -1] * 100

    results = []
    for f, score in zip(findings, risk_scores):
        f["ml_risk_score"] = round(float(score), 2)
        f["ml_risk_level"] = risk_to_level(score)
        results.append(f)

    return results


def risk_to_level(score):
    if score >= 90: return "Critical"
    if score >= 70: return "High"
    if score >= 40: return "Medium"
    return "Low"
