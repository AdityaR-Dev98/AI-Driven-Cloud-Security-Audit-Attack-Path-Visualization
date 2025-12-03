from neo4j import GraphDatabase
from app.config import settings
from app.utils.logger import logger


class Neo4jConnection:
    def __init__(self):
        try:
            self.driver = GraphDatabase.driver(
                settings.NEO4J_URI,
                auth=(settings.NEO4J_USER, settings.NEO4J_PASSWORD)
            )
            logger.info("Connected to Neo4j successfully.")
        except Exception as e:
            logger.error("Failed to connect to Neo4j.")
            logger.error(str(e))
            raise e

    def close(self):
        self.driver.close()

    def run_query(self, query, params=None):
        with self.driver.session() as session:
            return session.run(query, params or {})
