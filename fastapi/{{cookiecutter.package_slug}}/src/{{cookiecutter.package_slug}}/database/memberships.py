import logging
from uuid import UUID

from sqlalchemy import ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from {{cookiecutter.package_slug}}.database.platforms import PlatformBase
from {{cookiecutter.package_slug}}.database.roles import Role
from {{cookiecutter.package_slug}}.database.tenants import TenantBase
from {{cookiecutter.package_slug}}.database.users import User

logger = logging.getLogger(__name__)


class Membership(TenantBase):
    """A specific user within a tenant."""

    __tablename__ = "memberships"
    __table_args__ = (
        UniqueConstraint(
            "user_id",
            name=f"uq_{__tablename__}_user_id",
        ),
    )

    name = None

    role: Mapped[Role] = relationship(lazy="joined")
    role_id: Mapped[UUID] = mapped_column(
        ForeignKey(PlatformBase.metadata.tables["platform.roles"].c.id),
        nullable=False,
    )

    user: Mapped[User] = relationship(foreign_keys="Membership.user_id", lazy="joined")
    user_id: Mapped[UUID] = mapped_column(
        ForeignKey(PlatformBase.metadata.tables["platform.users"].c.id),
        nullable=False,
    )
