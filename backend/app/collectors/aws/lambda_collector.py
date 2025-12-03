from app.utils.aws_session import get_aws_session

def fetch_lambda_functions():
    """
    Collect Lambda functions: runtime, handler, role, environment variables (names only), vpc config
    """
    session = get_aws_session()
    lam = session.client("lambda")
    functions = []

    try:
        paginator = lam.get_paginator("list_functions")
        for page in paginator.paginate():
            for fn in page.get("Functions", []):
                name = fn.get("FunctionName")
                # Get function configuration for details
                try:
                    cfg = lam.get_function_configuration(FunctionName=name)
                except Exception as e:
                    cfg = {"error": str(e)}

                # Do not store raw env values — only whether env vars exist (safety)
                env_vars_present = bool(cfg.get("Environment", {}).get("Variables"))

                functions.append({
                    "service": "aws_lambda",
                    "function_name": name,
                    "runtime": cfg.get("Runtime"),
                    "role": cfg.get("Role"),
                    "env_vars_present": env_vars_present,
                    "vpc_config": cfg.get("VpcConfig"),
                    "last_modified": cfg.get("LastModified"),
                })
    except Exception as e:
        return {"error": str(e)}

    return functions
