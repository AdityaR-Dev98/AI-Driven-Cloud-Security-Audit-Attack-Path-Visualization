import pandas as pd
import os

def export_csv(findings, path="app/data/reports/findings.csv"):
    os.makedirs(os.path.dirname(path), exist_ok=True)

    df = pd.DataFrame(findings)
    df.to_csv(path, index=False)

    return path
