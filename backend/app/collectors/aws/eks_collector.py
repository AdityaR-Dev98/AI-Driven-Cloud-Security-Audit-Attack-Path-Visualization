from app.utils.aws_session import get_aws_session

def fetch_eks_clusters():
    """
    Fetch EKS clusters and basic config
    """
    session = get_aws_session()
    eks = session.client("eks")
    clusters_info = []

    try:
        cluster_names = eks.list_clusters().get("clusters", [])
        for name in cluster_names:
            try:
                cfg = eks.describe_cluster(name=name).get("cluster", {})
            except Exception as e:
                cfg = {"error": str(e)}

            clusters_info.append({
                "service": "aws_eks",
                "name": name,
                "endpoint": cfg.get("endpoint"),
                "public_access": cfg.get("resourcesVpcConfig", {}).get("endpointPublicAccess"),
                "cluster_security_group": cfg.get("resourcesVpcConfig", {}).get("clusterSecurityGroupId"),
                "kubernetes_version": cfg.get("version")
            })
    except Exception as e:
        return {"error": str(e)}

    return clusters_info
