from app.utils.aws_session import get_aws_session

def fetch_s3_buckets():
    """
    Fetch all S3 buckets and their ACLs + Public access settings
    """
    session = get_aws_session()
    s3 = session.client("s3")

    buckets_info = []

    try:
        # List all buckets
        response = s3.list_buckets()
        buckets = response.get('Buckets', [])

        for bucket in buckets:
            bucket_name = bucket['Name']

            # Default fields
            bucket_acl = {}
            public_access = {}

            # Fetch ACL
            try:
                bucket_acl = s3.get_bucket_acl(Bucket=bucket_name)
            except Exception as e:
                bucket_acl = {"error": str(e)}

            # Fetch public policy status
            try:
                public_access = s3.get_public_access_block(Bucket=bucket_name)
            except Exception:
                public_access = {"PublicAccessBlock": "NotConfigured"}

            # Build normalized output
            buckets_info.append({
                "service": "aws_s3",
                "bucket_name": bucket_name,
                "acl": bucket_acl,
                "public_access": public_access,
            })

        return buckets_info

    except Exception as e:
        return {"error": str(e)}
