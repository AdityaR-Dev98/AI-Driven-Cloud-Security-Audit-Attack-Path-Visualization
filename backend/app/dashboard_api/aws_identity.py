from fastapi import APIRouter
from app.utils.aws_session import get_aws_session

router = APIRouter()

@router.get("/aws/identity")
def get_aws_identity():
    session = get_aws_session()
    sts = session.client("sts")
    identity = sts.get_caller_identity()

    return {
        "account_id": identity.get("Account"),
        "user_arn": identity.get("Arn"),
        "user_id": identity.get("UserId")
    }
