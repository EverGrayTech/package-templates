"""baseline

Revision ID: 6454c4a03fdf
Revises:
Create Date: 2026-12-27 20:46:21.721184

"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = "6454c4a03fdf"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "memberships",
        sa.Column("role_id", sa.Uuid(), nullable=False),
        sa.Column("user_id", sa.Uuid(), nullable=False),
        sa.Column("created_by_id", sa.Uuid(), nullable=True),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["created_by_id"],
            ["platform.users.id"],
            name=op.f("memberships_created_by_id_fkey"),
        ),
        sa.ForeignKeyConstraint(
            ["role_id"], ["platform.roles.id"], name=op.f("memberships_role_id_fkey")
        ),
        sa.ForeignKeyConstraint(
            ["user_id"], ["platform.users.id"], name=op.f("memberships_user_id_fkey")
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("memberships_pkey")),
        sa.UniqueConstraint("user_id", name="uq_memberships_user_id"),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("memberships")
