def check_lambda_rules(functions):
    findings = []
    for f in functions:
        if not f.get("env_encrypted"):
            findings.append({
                "service": "lambda",
                "resource": f.get("name"),
                "severity": "high",
                "description": "Lambda environment variables not encrypted"
            })
        if "admin" in str(f.get("role", "")).lower():
            findings.append({
                "service": "lambda",
                "resource": f.get("name"),
                "severity": "medium",
                "description": "Lambda function uses high-privilege role"
            })
    return findings
