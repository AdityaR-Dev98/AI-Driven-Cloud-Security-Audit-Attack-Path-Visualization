import json
import random

def fetch_mock_resources():
    """
    Returns mock AWS resource data in the same format as real collectors.
    This is used for demo mode when AWS credentials are not available.
    """

    mock_s3 = [
        {
            "bucket_name": "public-bucket-demo",
            "is_public": True,
            "acl": {"Grants": [{"Grantee": {"URI": "http://acs.amazonaws.com/groups/global/AllUsers"}}]},
            "public_access": {"PublicAccessBlock": "NotConfigured"}
        },
        {
            "bucket_name": "private-bucket-demo",
            "is_public": False,
            "acl": {"Grants": []},
            "public_access": {"PublicAccessBlock": "Enabled"}
        }
    ]

    mock_ec2 = [
        {
            "instance_id": "i-demo12345",
            "public_ip": "3.123.45.67",
            "security_groups": [
                {
                    "group_id": "sg-openworld",
                    "inbound_rules": [
                        {"IpRanges": [{"CidrIp": "0.0.0.0/0"}], "FromPort": 22, "ToPort": 22}
                    ]
                }
            ]
        },
        {
            "instance_id": "i-demo67890",
            "public_ip": None,
            "security_groups": [
                {
                    "group_id": "sg-private",
                    "inbound_rules": [
                        {"IpRanges": [{"CidrIp": "10.0.0.0/16"}], "FromPort": 80, "ToPort": 80}
                    ]
                }
            ]
        }
    ]

    mock_iam = [
        {
            "username": "admin-demo",
            "attached_policies": [{"PolicyName": "AdministratorAccess"}]
        },
        {
            "username": "developer-demo",
            "attached_policies": [{"PolicyName": "ReadOnlyAccess"}]
        }
    ]

    mock_rds = [
        {
            "db_identifier": "demo-rds-1",
            "publicly_accessible": True,
            "storage_encrypted": False
        }
    ]

    mock_lambda = [
        {
            "function_name": "demo-lambda",
            "role": "admin-demo",
            "env_vars_present": True,
            "vpc_config": None
        }
    ]

    mock_vpc = {
        "network_acls": [
            {
                "network_acl_id": "acl-123",
                "entries": [
                    {"RuleAction": "allow", "CidrBlock": "0.0.0.0/0", "RuleNumber": 100}
                ]
            }
        ]
    }

    mock_eks = [
        {"name": "demo-cluster", "public_access": True}
    ]

    mock_cloudtrail = [
        {"name": "demo-trail", "is_logging": False}
    ]

    return {
        "s3": mock_s3,
        "ec2": mock_ec2,
        "iam": mock_iam,
        "rds": mock_rds,
        "lambda": mock_lambda,
        "vpc": mock_vpc,
        "eks": mock_eks,
        "cloudtrail": mock_cloudtrail
    }
