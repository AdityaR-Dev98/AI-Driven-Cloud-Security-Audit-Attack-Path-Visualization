def check_s3_rules(buckets):
    findings = []
    for b in buckets:
        if b.get("public"):
            findings.append({
                "service": "s3",
                "resource": b.get("name"),
                "severity": "high",
                "description": "Publicly accessible S3 bucket"
            })
        if not b.get("encryption"):
            findings.append({
                "service": "s3",
                "resource": b.get("name"),
                "severity": "medium",
                "description": "S3 bucket has no encryption enabled"
            })
        if not b.get("versioning"):
            findings.append({
                "service": "s3",
                "resource": b.get("name"),
                "severity": "low",
                "description": "S3 bucket versioning disabled"
            })
    return findings
