import logging

from sqlalchemy import Index, text

from {{cookiecutter.package_slug}}.database.platforms import PlatformBase

logger = logging.getLogger(__name__)


class Role(PlatformBase):
    """A specific permission set that a User can have."""

    __tablename__ = "roles"
    __table_args__ = (
        Index(
            f"ix_{__tablename__}_unique",
            text("lower(name)"),
            unique=True,
        ),
        {"schema": "platform"},
    )
