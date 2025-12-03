def check_eks_rules(clusters):
    findings = []
    for c in clusters:
        if c.get("public_endpoint"):
            findings.append({
                "service": "eks",
                "resource": c.get("name"),
                "severity": "high",
                "description": "EKS cluster API endpoint is publicly accessible"
            })
    return findings
