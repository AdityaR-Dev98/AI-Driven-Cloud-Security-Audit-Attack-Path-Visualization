def check_cloudtrail_rules(trails):
    findings = []

    if not trails:
        findings.append({
            "service": "cloudtrail",
            "severity": "high",
            "description": "CloudTrail is disabled for the account.",
        })
        return findings

    for ct in trails:
        if not ct.get("enabled", False):
            findings.append({
                "service": "cloudtrail",
                "severity": "high",
                "description": f"CloudTrail '{ct.get('name')}' is disabled."
            })

        if not ct.get("multi_region", False):
            findings.append({
                "service": "cloudtrail",
                "severity": "medium",
                "description": f"CloudTrail '{ct.get('name')}' is not multi-region."
            })

        if not ct.get("encrypted", False):
            findings.append({
                "service": "cloudtrail",
                "severity": "medium",
                "description": f"CloudTrail '{ct.get('name')}' lacks log encryption."
            })

    return findings
