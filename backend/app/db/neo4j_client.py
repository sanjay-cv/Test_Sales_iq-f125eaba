from neo4j import GraphDatabase
from app.core.config import settings
from loguru import logger

class Neo4jClient:
    _driver = None

    @classmethod
    def get_driver(cls):
        if cls._driver is None:
            cls._driver = GraphDatabase.driver(
                settings.NEO4J_URI, auth=(settings.NEO4J_USER, settings.NEO4J_PASSWORD)
            )
        return cls._driver

    @classmethod
    def close(cls):
        if cls._driver:
            cls._driver.close()
            cls._driver = None

    @classmethod
    def execute_cypher(cls, query: str, params: dict = None):
        driver = cls.get_driver()
        params = params or {}
        with driver.session() as session:
            try:
                result = session.run(query, **params)
                logger.info(f"Cypher executed: {query}, params: {params}")
                return [record.data() for record in result]
            except Exception as e:
                logger.error(f"Neo4j error: {e}")
                raise
