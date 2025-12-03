from app.utils.aws_session import get_aws_session
from app.utils.logger import logger


def fetch_vpc_data():
    """
    Collects high-level VPC configuration:
    - Network ACLs
    - Route tables
    - Security groups
    """
    try:
        session = get_aws_session()
        ec2 = session.client("ec2")

        nacls = ec2.describe_network_acls().get("NetworkAcls", [])
        route_tables = ec2.describe_route_tables().get("RouteTables", [])
        security_groups = ec2.describe_security_groups().get("SecurityGroups", [])

        return {
            "network_acls": nacls,
            "route_tables": route_tables,
            "security_groups": security_groups
        }

    except Exception as e:
        logger.error("Failed to fetch VPC data")
        logger.error(str(e))
        return {
            "network_acls": [],
            "route_tables": [],
            "security_groups": [],
            "error": str(e)
        }
