"""baseline

Revision ID: fee4fd7774de
Revises:
Create Date: 2026-12-27 20:46:21.297149

"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = "fee4fd7774de"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "roles",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column("name", sa.String(length=255), nullable=False),
        sa.PrimaryKeyConstraint("id", name=op.f("roles_pkey")),
        schema="platform",
    )
    op.create_index(
        "ix_roles_unique",
        "roles",
        [sa.literal_column("lower(name)")],
        unique=True,
        schema="platform",
    )
    op.create_table(
        "tenants",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column("name", sa.String(length=255), nullable=False),
        sa.PrimaryKeyConstraint("id", name=op.f("tenants_pkey")),
        schema="platform",
    )
    op.create_index(
        "ix_tenants_unique",
        "tenants",
        [sa.literal_column("lower(name)")],
        unique=True,
        schema="platform",
    )
    op.create_table(
        "users",
        sa.Column("clerk_id", sa.String(length=255), nullable=False),
        sa.Column("email", sa.String(length=255), nullable=False),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column("name", sa.String(length=255), nullable=False),
        sa.PrimaryKeyConstraint("id", name=op.f("users_pkey")),
        sa.UniqueConstraint("clerk_id", name=op.f("users_clerk_id_key")),
        schema="platform",
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("users", schema="platform")
    op.drop_index("ix_tenants_unique", table_name="tenants", schema="platform")
    op.drop_table("tenants", schema="platform")
    op.drop_index("ix_roles_unique", table_name="roles", schema="platform")
    op.drop_table("roles", schema="platform")
