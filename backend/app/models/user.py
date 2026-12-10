from sqlalchemy import Column, String, Boolean
from app.core.database import Base


class User(Base):
    """Keycloak-synced user model."""

    __tablename__ = "users"

    id = Column(String, primary_key=True, comment="Keycloak sub (subject)")
    email = Column(String, unique=True, nullable=True, comment="User email")
    full_name = Column(String, nullable=True, comment="Display name")
    is_active = Column(Boolean, default=True, comment="Account active status")
    created_at = Column(String, comment="ISO timestamp")
    updated_at = Column(String, comment="ISO timestamp")
