import json
from app.analyzer.parsers.normalize import normalize_aws_raw

from app.analyzer.rules.aws_s3_rules import check_s3_rules
from app.analyzer.rules.aws_ec2_rules import check_ec2_rules
from app.analyzer.rules.aws_iam_rules import check_iam_rules
from app.analyzer.rules.aws_rds_rules import check_rds_rules
from app.analyzer.rules.aws_lambda_rules import check_lambda_rules
from app.analyzer.rules.aws_vpc_rules import check_vpc_rules
from app.analyzer.rules.aws_eks_rules import check_eks_rules
from app.analyzer.rules.aws_cloudtrail_rules import check_cloudtrail_rules

from app.compliance.mapping_engine import ComplianceMapper

mapper = ComplianceMapper()

from app.analyzer.schema import enforce_finding_schema

def run_rules_engine(raw_data):
    normalized = normalize_aws_raw(raw_data)
    findings = []

    findings.extend(check_s3_rules(normalized["s3_buckets"]))
    findings.extend(check_ec2_rules(normalized["ec2_instances"]))
    findings.extend(check_iam_rules(normalized["iam_users"]))
    findings.extend(check_rds_rules(normalized["rds_instances"]))
    findings.extend(check_lambda_rules(normalized["lambda_functions"]))
    findings.extend(check_vpc_rules(normalized["vpc"]))
    findings.extend(check_eks_rules(normalized["eks_clusters"]))
    findings.extend(check_cloudtrail_rules(normalized["cloudtrail"]))

    out = []
    for f in findings:
        f = enforce_finding_schema(f)
        f["compliance"] = mapper.map(f["description"])
        out.append(f)

    return out


def save_findings_to_file(findings, filepath="app/data/findings/aws_findings.json"):
    with open(filepath, "w") as f:
        json.dump(findings, f, indent=4)
