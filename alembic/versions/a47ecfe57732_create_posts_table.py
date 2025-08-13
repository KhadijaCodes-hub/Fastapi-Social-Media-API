"""create posts table

Revision ID: a47ecfe57732
Revises: 
Create Date: 2025-08-12 13:42:50.461502

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a47ecfe57732'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table("posts",
                    sa.Column("id",sa.Integer(),primary_key=True,nullable=False),
                    sa.Column("title",sa.String(),nullable=False))
    pass


def downgrade() -> None:
    op.drop_table("posts")
    pass
