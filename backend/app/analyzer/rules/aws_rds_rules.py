def check_rds_rules(instances):
    findings = []
    for r in instances:
        if r.get("public"):
            findings.append({
                "service": "rds",
                "resource": r.get("id"),
                "severity": "high",
                "description": "RDS instance has public accessibility enabled"
            })
        if not r.get("encrypted"):
            findings.append({
                "service": "rds",
                "resource": r.get("id"),
                "severity": "medium",
                "description": "RDS instance storage is not encrypted"
            })
    return findings
