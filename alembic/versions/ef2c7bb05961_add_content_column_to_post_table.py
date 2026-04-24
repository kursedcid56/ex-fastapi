"""add content column to post table

Revision ID: ef2c7bb05961
Revises: a17cbe3ae331
Create Date: 2026-04-08 21:11:44.248384

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ef2c7bb05961'
down_revision: Union[str, Sequence[str], None] = 'a17cbe3ae331'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('post', sa.Column('content', sa.String(), nullable=False))
    pass


def downgrade() -> None:
    op.drop_column('post', 'content')
    pass
