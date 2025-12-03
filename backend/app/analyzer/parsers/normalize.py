def normalize_aws_raw(raw):
    normalized = {}

    normalized["s3_buckets"] = []
    for b in raw.get("s3", []):
        normalized["s3_buckets"].append({
            "name": b.get("Name"),
            "public": b.get("Public", False),
            "encryption": b.get("Encryption", False),
            "versioning": b.get("Versioning", False)
        })

    normalized["ec2_instances"] = []
    for inst in raw.get("ec2", []):
        normalized["ec2_instances"].append({
            "id": inst.get("InstanceId"),
            "public_ip": inst.get("PublicIpAddress"),
            "sg_ids": inst.get("SecurityGroups", [])
        })

    normalized["iam_users"] = []
    for u in raw.get("iam", []):
        normalized["iam_users"].append({
            "username": u.get("username"),
            "policies": [p["PolicyName"] for p in u.get("attached_policies", [])],
            "mfa_enabled": u.get("mfa_enabled", False)
        })

    normalized["rds_instances"] = []
    for r in raw.get("rds", []):
        normalized["rds_instances"].append({
            "id": r.get("DBInstanceIdentifier"),
            "public": r.get("PubliclyAccessible", False),
            "encrypted": r.get("StorageEncrypted", False)
        })

    normalized["lambda_functions"] = []
    for f in raw.get("lambda", []):
        normalized["lambda_functions"].append({
            "name": f.get("FunctionName"),
            "role": f.get("Role"),
            "env_encrypted": f.get("EnvEncrypted", True)
        })

    vpc_raw = raw.get("vpc", {})
    normalized["vpc"] = {
        "acls": vpc_raw.get("network_acls", []),
        "route_tables": vpc_raw.get("route_tables", []),
        "security_groups": vpc_raw.get("security_groups", [])
    }

    normalized["eks_clusters"] = []
    for c in raw.get("eks", []):
        normalized["eks_clusters"].append({
            "name": c.get("name"),
            "public_endpoint": c.get("public_endpoint", False)
        })

    raw_ct = raw.get("cloudtrail", [])
    normalized["cloudtrail"] = []
    if isinstance(raw_ct, list):
        for ct in raw_ct:
            if isinstance(ct, dict):
                normalized["cloudtrail"].append({
                    "name": ct.get("name", "unknown"),
                    "enabled": ct.get("enabled", False),
                    "multi_region": ct.get("multi_region", False),
                    "encrypted": ct.get("encrypted", False)
                })

    return normalized
