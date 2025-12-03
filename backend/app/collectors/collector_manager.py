import json
import traceback

from app.utils.logger import logger

from app.collectors.aws.s3_collector import fetch_s3_buckets
from app.collectors.aws.ec2_collector import fetch_ec2_instances
from app.collectors.aws.iam_collector import fetch_iam_users
from app.collectors.aws.rds_collector import fetch_rds_instances
from app.collectors.aws.lambda_collector import fetch_lambda_functions
from app.collectors.aws.vpc_collector import fetch_vpc_data
from app.collectors.aws.eks_collector import fetch_eks_clusters
from app.collectors.aws.cloudtrail_collector import fetch_cloudtrail_status

from app.collectors.mock.mock_collector import fetch_mock_resources


class CollectorManager:
    def __init__(self, mock=False):
        self.mock = mock

    def collect_all(self):
        logger.info(f"CollectorManager: Starting collection (mock={self.mock})")

        if self.mock:
            return self._collect_mock()

        return self._collect_aws()

    def _collect_aws(self):
        try:
            logger.info("Collecting AWS resources...")

            s3_data = fetch_s3_buckets()
            ec2_data = fetch_ec2_instances()
            iam_data = fetch_iam_users()
            rds_data = fetch_rds_instances()
            lambda_data = fetch_lambda_functions()
            vpc_data = fetch_vpc_data()
            eks_data = fetch_eks_clusters()
            cloudtrail_data = fetch_cloudtrail_status()

            combined = {
                "aws": {
                    "s3": s3_data,
                    "ec2": ec2_data,
                    "iam": iam_data,
                    "rds": rds_data,
                    "lambda": lambda_data,
                    "vpc": vpc_data,
                    "eks": eks_data,
                    "cloudtrail": cloudtrail_data,
                }
            }

            with open("app/data/raw/aws_raw.json", "w") as f:
                json.dump(combined["aws"], f, indent=4)

            return combined

        except Exception as e:
            logger.error("Error during AWS collection")
            logger.error(str(e))
            logger.error(traceback.format_exc())
            return {"error": str(e)}

    def _collect_mock(self):
        try:
            logger.info("Collecting MOCK resources...")

            mock_data = fetch_mock_resources()

            with open("app/data/raw/aws_mock_raw.json", "w") as f:
                json.dump(mock_data, f, indent=4)

            return {"aws": mock_data}

        except Exception as e:
            logger.error("Error during MOCK collection")
            logger.error(str(e))
            logger.error(traceback.format_exc())
            return {"error": str(e)}


def collect_all(mock=False):
    manager = CollectorManager(mock=mock)
    return manager.collect_all()
