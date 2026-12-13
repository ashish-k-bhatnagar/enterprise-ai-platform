"""Text-to-SQL agent with validation before execution."""
from app.gateway.llm_gateway import LLMGateway
from app.security.sql_validator import SQLValidator


class SQLAgent:
    def __init__(self, dialect: str = "bigquery") -> None:
        self.llm = LLMGateway()
        self.validator = SQLValidator(dialect=dialect)

    def generate_sql(self, question: str) -> str:
        prompt = f"Write one read-only {self.validator.dialect} SQL query for: {question}. Return SQL only."
        return self.llm.complete(prompt, task="sql").strip().strip("`")

    def run(self, question: str, user=None) -> dict:
        sql = self.generate_sql(question)
        self.validator.validate(sql)  # raises ValueError if unsafe
        # TODO: execute with google.cloud.bigquery.Client().query(sql)
        return {"answer": f"Validated SQL:\n{sql}", "sources": ["bigquery"]}
