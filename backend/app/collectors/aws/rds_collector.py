from app.utils.aws_session import get_aws_session

def fetch_rds_instances():
    """
    Fetch RDS instances and important configuration (publicly accessible, storage encryption, endpoint).
    """
    session = get_aws_session()
    rds = session.client("rds")

    results = []
    try:
        resp = rds.describe_db_instances()
        for db in resp.get("DBInstances", []):
            results.append({
                "service": "aws_rds",
                "db_identifier": db.get("DBInstanceIdentifier"),
                "engine": db.get("Engine"),
                "endpoint": db.get("Endpoint", {}).get("Address"),
                "publicly_accessible": db.get("PubliclyAccessible"),
                "storage_encrypted": db.get("StorageEncrypted"),
                "instance_class": db.get("DBInstanceClass"),
                "multi_az": db.get("MultiAZ"),
                "region": session.region_name
            })
    except Exception as e:
        return {"error": str(e)}

    return results
