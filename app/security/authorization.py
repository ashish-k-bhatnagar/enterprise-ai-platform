"""Header-based role check. Replace with your IdP (e.g. Google IAP / OIDC JWT) in production."""
from fastapi import Header
from pydantic import BaseModel

ROLE_PERMISSIONS = {
    "viewer": {"research", "document"},
    "analyst": {"research", "document", "analysis", "sql"},
    "admin": {"research", "document", "analysis", "sql"},
}


class User(BaseModel):
    user_id: str
    role: str = "viewer"

    def can(self, route: str) -> bool:
        return route in ROLE_PERMISSIONS.get(self.role, set())


def get_current_user(x_user_id: str = Header("anonymous"), x_user_role: str = Header("viewer")) -> User:
    return User(user_id=x_user_id, role=x_user_role)


def authorize(user: User | None, route: str) -> None:
    if user is not None and not user.can(route):
        raise PermissionError(f"Role '{user.role}' may not use the {route} agent")
