"""add foriegn key to posts table

Revision ID: a7efe5494a7f
Revises: 49ec6c13e0bf
Create Date: 2025-08-12 19:56:14.784536

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a7efe5494a7f'
down_revision: Union[str, Sequence[str], None] = '49ec6c13e0bf'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("posts",sa.Column("owner_id",sa.Integer(),nullable=False))
    op.create_foreign_key("posts_users_fkey",source_table="posts",referent_table="users",local_cols=["owner_id"],remote_cols=["id"],ondelete="CASCADE")
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint("posts_users_fkey",table_name="posts")
    op.drop_column("posts","owner_id")
    pass
