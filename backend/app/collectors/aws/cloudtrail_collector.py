from app.utils.aws_session import get_aws_session

def fetch_cloudtrail_status():
    """
    Fetch CloudTrail trails and configuration
    """
    session = get_aws_session()
    ct = session.client("cloudtrail")
    trails_info = []

    try:
        trails = ct.describe_trails().get("trailList", [])
        for t in trails:
            status = {}
            try:
                status = ct.get_trail_status(Name=t.get("Name"))
            except Exception:
                status = {"error": "status_unavailable"}

            trails_info.append({
                "service": "aws_cloudtrail",
                "name": t.get("Name"),
                "s3_bucket": t.get("S3BucketName"),
                "is_multi_region_trail": t.get("IsMultiRegionTrail"),
                "is_logging": status.get("IsLogging")
            })
    except Exception as e:
        return {"error": str(e)}

    return trails_info
