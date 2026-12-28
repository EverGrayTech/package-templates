"""seed owner role

Revision ID: a3c1f07b52de
Revises: fee4fd7774de
Create Date: 2026-12-27 21:00:00.000000

"""

from typing import Sequence, Union
from uuid import uuid7

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects.postgresql import insert

# revision identifiers, used by Alembic.
revision: str = "a3c1f07b52de"
down_revision: Union[str, Sequence[str], None] = "fee4fd7774de"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

# A frozen copy of the role name, so later changes to the code don't alter history.
_OWNER_ROLE = "Owner"

_roles = sa.table(
    "roles",
    sa.column("id", sa.Uuid()),
    sa.column("name", sa.String(255)),
    schema="platform",
)


def upgrade() -> None:
    """Upgrade schema."""
    # The role may already exist, since downgrading keeps it.
    op.execute(
        insert(_roles)
        .values(id=uuid7(), name=_OWNER_ROLE)
        .on_conflict_do_nothing(index_elements=[sa.text("lower(name)")])
    )


def downgrade() -> None:
    """Downgrade schema."""
    # Keep the role, since memberships in tenant schemas may refer to it.
