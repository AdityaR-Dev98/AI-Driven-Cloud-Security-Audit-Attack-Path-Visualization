normalized = {
    "s3_buckets": [
        {
            "name": str,
            "public": bool,
            "encryption": bool,
            "versioning": bool,
        }
    ],
    "ec2_instances": [
        {
            "id": str,
            "public_ip": str or None,
            "sg_ids": list[str],
        }
    ],
    "iam_users": [
        {
            "username": str,
            "policies": list[str],
            "mfa_enabled": bool
        }
    ],
    "rds_instances": [
        {
            "id": str,
            "public": bool,
            "encrypted": bool
        }
    ],
    "lambda_functions": [
        {
            "name": str,
            "role": str,
            "env_encrypted": bool
        }
    ],
    "vpc": {
        "acls": list[ACL_OBJECT],
        "route_tables": list[ROUTE_TABLE_OBJECT],
        "security_groups": list[SG_OBJECT]
    },
    "eks_clusters": [
        {
            "name": str,
            "public_endpoint": bool
        }
    ],
    "cloudtrail": {
        "enabled": bool,
        "multi_region": bool,
        "encrypted": bool
    }
}
