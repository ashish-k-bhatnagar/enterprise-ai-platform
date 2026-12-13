import pytest

from app.security.sql_validator import SQLValidator


def test_select_allowed():
    SQLValidator().validate("SELECT id FROM clients LIMIT 10")


@pytest.mark.parametrize("sql", ["DROP TABLE clients", "DELETE FROM clients", "SELECT 1; DROP TABLE x"])
def test_unsafe_blocked(sql):
    with pytest.raises(ValueError):
        SQLValidator().validate(sql)
