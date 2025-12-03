def check_iam_rules(users):
    findings = []
    for u in users:
        policies = u.get("policies", [])
        username = u.get("username")

        if any("AdministratorAccess" in p for p in policies):
            findings.append({
                "service": "iam",
                "resource": username,
                "severity": "high",
                "description": "IAM user has AdministratorAccess"
            })

        if not u.get("mfa_enabled"):
            findings.append({
                "service": "iam",
                "resource": username,
                "severity": "medium",
                "description": "IAM user does not have MFA enabled"
            })
    return findings
