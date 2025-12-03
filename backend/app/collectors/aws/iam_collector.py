from app.utils.aws_session import get_aws_session

def fetch_iam_users():
    """
    Fetch IAM users and attached policies
    """
    session = get_aws_session()
    iam = session.client("iam")

    users_info = []

    try:
        users = iam.list_users().get('Users', [])

        for user in users:
            username = user['UserName']

            # Attached policies
            attached_policies = iam.list_attached_user_policies(UserName=username).get('AttachedPolicies', [])

            users_info.append({
                "service": "aws_iam",
                "username": username,
                "attached_policies": attached_policies
            })

        return users_info

    except Exception as e:
        return {"error": str(e)}
