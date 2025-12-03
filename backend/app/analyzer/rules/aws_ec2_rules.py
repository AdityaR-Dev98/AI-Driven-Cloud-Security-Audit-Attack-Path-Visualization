def check_ec2_rules(instances):
    findings = []
    for inst in instances:
        if inst.get("public_ip"):
            findings.append({
                "service": "ec2",
                "resource": inst.get("id"),
                "severity": "medium",
                "description": "EC2 Instance has a public IP"
            })
        if any(sg for sg in inst.get("sg_ids", []) if sg == "sg-open"):
            findings.append({
                "service": "ec2",
                "resource": inst.get("id"),
                "severity": "high",
                "description": "EC2 instance attached to an overly permissive Security Group"
            })
    return findings
