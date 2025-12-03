import pandas as pd

def preprocess_findings(findings):
    rows = []

    for f in findings:
        rows.append({
            "issue": f["issue"],
            "severity_numeric": f["severity_numeric"],
            "resource": f.get("resource", ""),
            "description": f["description"]
        })

    return pd.DataFrame(rows)


