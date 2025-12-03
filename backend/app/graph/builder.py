import networkx as nx
from app.graph.neo4j_utils import Neo4jConnection
from app.utils.logger import logger
import json


class AttackGraphBuilder:

    def __init__(self):
        self.G = nx.DiGraph()
        self.neo = Neo4jConnection()

    def add_node(self, node_id, node_type, metadata):
        self.G.add_node(node_id, type=node_type, **metadata)

    def add_edge(self, src, dst, relation):
        self.G.add_edge(src, dst, relation=relation)

    def build_from_aws(self, normalized):
        logger.info("Building AWS Attack Graph...")

        for b in normalized["s3"]:
            bid = f"s3:{b['bucket_name']}"
            self.add_node(bid, "S3Bucket", {
                "public": b.get("is_public", False)
            })

        for user in normalized["iam"]:
            uid = f"iam:{user['username']}"
            self.add_node(uid, "IAMUser", {})

            for pol in user.get("attached_policies", []):
                pid = f"policy:{pol['PolicyName']}"
                self.add_node(pid, "IAMPolicy", {})
                self.add_edge(uid, pid, "has_policy")

        for inst in normalized["ec2"]:
            iid = f"ec2:{inst['instance_id']}"
            self.add_node(iid, "EC2Instance", {
                "public_ip": inst.get("public_ip")
            })

            for sg in inst.get("security_groups", []):
                sgid = f"sg:{sg['group_id']}"
                self.add_node(sgid, "SecurityGroup", {})
                self.add_edge(iid, sgid, "assigned_sg")

                for rule in sg.get("inbound_rules", []):
                    for r in rule.get("IpRanges", []):
                        if r.get("CidrIp") == "0.0.0.0/0":
                            self.add_edge(sgid, iid, "open_to_world")

        for rds in normalized["rds"]:
            rid = f"rds:{rds['db_identifier']}"
            self.add_node(rid, "RDSInstance", {
                "publicly_accessible": rds.get("publicly_accessible")
            })

            for inst in normalized["ec2"]:
                if inst.get("public_ip"):
                    self.add_edge(f"ec2:{inst['instance_id']}", rid, "can_reach")

        for fn in normalized["lambda"]:
            lid = f"lambda:{fn['function_name']}"
            self.add_node(lid, "LambdaFunction", {})
            self.add_edge(lid, f"iam:{fn['role']}", "uses_role")

        for acl in normalized["vpc"].get("network_acls", []):
            acl_id = f"acl:{acl['NetworkAclId']}"
            self.add_node(acl_id, "NetworkACL", {})

        for cluster in normalized["eks"]:
            cid = f"eks:{cluster['name']}"
            self.add_node(cid, "EKSCluster", {
                "public_access": cluster.get("public_access")
            })

        for ct in normalized["cloudtrail"]:
            tid = f"cloudtrail:{ct['name']}"
            self.add_node(tid, "CloudTrailTrail", {
                "is_logging": ct.get("is_logging")
            })

        logger.info(f"AWS Attack Graph built. Nodes={len(self.G.nodes())}, Edges={len(self.G.edges())}")

    def export_networkx_json(self, path="app/data/attack_graph.json"):
        data = nx.readwrite.json_graph.node_link_data(self.G)
        with open(path, "w") as f:
            json.dump(data, f, indent=4)
        return data

    def push_to_neo4j(self):
        logger.info("Pushing Attack Graph to Neo4j...")

        self.neo.run_query("MATCH (n) DETACH DELETE n")

        for node_id, attrs in self.G.nodes(data=True):
            q = """
            MERGE (n:Resource {id: $id})
            SET n += $attrs
            """
            self.neo.run_query(q, {"id": node_id, "attrs": attrs})

        for src, dst, attrs in self.G.edges(data=True):
            q = """
            MATCH (a:Resource {id: $src})
            MATCH (b:Resource {id: $dst})
            MERGE (a)-[:REL {type: $type}]->(b)
            """
            self.neo.run_query(q, {"src": src, "dst": dst, "type": attrs["relation"]})

        logger.info("Attack Graph successfully stored in Neo4j.")
