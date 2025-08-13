"""add content column inside posts

Revision ID: 2202a7374431
Revises: a47ecfe57732
Create Date: 2025-08-12 15:35:13.580293

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '2202a7374431'
down_revision: Union[str, Sequence[str], None] = 'a47ecfe57732'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("posts",
        sa.Column("content",sa.String(),nullable=False))
    pass


def downgrade() -> None:
    op.drop_column("posts","content")
    pass
