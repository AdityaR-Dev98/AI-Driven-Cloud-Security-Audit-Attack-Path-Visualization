def is_public_cidr(cidr):
    """Check if the given CIDR is public (0.0.0.0/0)."""
    return cidr == "0.0.0.0/0"


def is_admin_policy(policy_name):
    """Detect if IAM policy is admin level."""

    admin_indicators = [
        "AdministratorAccess",
        "PowerUserAccess",
        "FullAccess"
    ]

    return policy_name in admin_indicators


def has_sensitive_env_vars(env_dict):
    """Simple check for potential secrets in env variables."""
    if not env_dict:
        return False

    sensitive_keywords = ["password", "secret", "token", "apikey", "key"]
    for k in env_dict.keys():
        if any(s in k.lower() for s in sensitive_keywords):
            return True
    return False
