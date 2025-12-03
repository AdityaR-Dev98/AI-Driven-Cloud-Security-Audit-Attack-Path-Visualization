import boto3
import os
from app.config import settings
from app.utils.logger import logger


def get_aws_session():
    try:
        session = boto3.Session(
            aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
            aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
            region_name=settings.AWS_REGION
        )
        logger.info("AWS session created successfully.")
        return session

    except Exception as e:
        logger.error("Failed to create AWS session.")
        logger.error(str(e))
        raise e
