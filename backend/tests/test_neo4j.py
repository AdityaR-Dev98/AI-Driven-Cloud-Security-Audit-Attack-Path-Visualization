from app.graph.neo4j_utils import Neo4jConnection

try:
    db = Neo4jConnection()
    result = db.run_query("RETURN 'Neo4j Connected Successfully' AS msg")

    for r in result:
        print(r["msg"])
except Exception as e:
    print("Neo4j Connection Error:", e)
