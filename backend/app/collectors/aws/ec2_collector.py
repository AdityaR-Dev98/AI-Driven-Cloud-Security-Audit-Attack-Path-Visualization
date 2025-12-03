from app.utils.aws_session import get_aws_session

def fetch_ec2_instances():
    """
    Fetch EC2 instance metadata including:
    - Instance ID
    - Instance type
    - Public/Private IPs
    - Security groups + inbound rules
    """
    session = get_aws_session()
    ec2 = session.client("ec2")

    instances_info = []

    try:
        response = ec2.describe_instances()
        reservations = response.get("Reservations", [])

        for res in reservations:
            for inst in res.get("Instances", []):
                security_groups = []

                # Extract security group rules
                for sg in inst.get("SecurityGroups", []):
                    sg_id = sg["GroupId"]
                    sg_name = sg["GroupName"]

                    # Fetch full SG info
                    sg_details = ec2.describe_security_groups(GroupIds=[sg_id])
                    inbound_rules = sg_details["SecurityGroups"][0].get("IpPermissions", [])

                    security_groups.append({
                        "group_id": sg_id,
                        "group_name": sg_name,
                        "inbound_rules": inbound_rules
                    })

                instances_info.append({
                    "service": "aws_ec2",
                    "instance_id": inst.get("InstanceId"),
                    "instance_type": inst.get("InstanceType"),
                    "public_ip": inst.get("PublicIpAddress"),
                    "private_ip": inst.get("PrivateIpAddress"),
                    "security_groups": security_groups
                })

        return instances_info

    except Exception as e:
        return {"error": str(e)}
