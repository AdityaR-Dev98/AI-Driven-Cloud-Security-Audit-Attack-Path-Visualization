def generate_mock_attack_paths():
    """
    A predefined mock attack graph for demonstration.
    """

    return {
        "nodes": [
            {"id": "s3:public-bucket-demo", "type": "S3Bucket", "public": True},
            {"id": "iam:admin-demo", "type": "IAMUser"},
            {"id": "policy:AdministratorAccess", "type": "IAMPolicy"},
            {"id": "ec2:i-demo12345", "type": "EC2Instance", "public_ip": "3.123.45.67"},
            {"id": "rds:demo-rds-1", "type": "RDSInstance", "publicly_accessible": True}
        ],
        "links": [
            {"source": "s3:public-bucket-demo", "target": "iam:admin-demo", "relation": "exposed_to"},
            {"source": "iam:admin-demo", "target": "policy:AdministratorAccess", "relation": "has_policy"},
            {"source": "policy:AdministratorAccess", "target": "ec2:i-demo12345", "relation": "compromise_path"},
            {"source": "ec2:i-demo12345", "target": "rds:demo-rds-1", "relation": "can_reach"}
        ]
    }
