def check_vpc_rules(vpc):
    findings = []

    for acl in vpc.get("acls", []):
        acl_id = acl.get("NetworkAclId")
        for entry in acl.get("Entries", []):
            if entry.get("CidrBlock") == "0.0.0.0/0" and entry.get("RuleAction") == "allow" and entry.get("Egress") is False:
                findings.append({
                    "service": "vpc",
                    "resource": acl_id,
                    "severity": "high",
                    "description": "Inbound ACL rule allows traffic from 0.0.0.0/0"
                })

    for sg in vpc.get("security_groups", []):
        sg_id = sg.get("GroupId")
        for perm in sg.get("IpPermissions", []):
            for ip in perm.get("IpRanges", []):
                if ip.get("CidrIp") == "0.0.0.0/0":
                    findings.append({
                        "service": "vpc",
                        "resource": sg_id,
                        "severity": "high",
                        "description": "Security Group inbound open to the world"
                    })

    return findings
