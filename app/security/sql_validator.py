"""Blocks anything except a single read-only SELECT, using sqlglot's parser."""
import sqlglot
from sqlglot import exp

FORBIDDEN = (exp.Insert, exp.Update, exp.Delete, exp.Drop, exp.Create, exp.Alter, exp.Command, exp.Merge)


class SQLValidator:
    def __init__(self, dialect: str = "bigquery", max_limit: int = 10000) -> None:
        self.dialect = dialect
        self.max_limit = max_limit

    def validate(self, sql: str) -> exp.Expression:
        statements = sqlglot.parse(sql, read=self.dialect)
        if len(statements) != 1 or statements[0] is None:
            raise ValueError("Exactly one SQL statement is allowed")
        tree = statements[0]
        if not isinstance(tree, (exp.Select, exp.Union)):
            raise ValueError("Only SELECT queries are allowed")
        if any(tree.find_all(*FORBIDDEN)):
            raise ValueError("Query contains a forbidden operation")
        return tree
