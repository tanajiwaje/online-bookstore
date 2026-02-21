"""add role column to user

Revision ID: d8f3b2a1c9e4
Revises: c471c4f5179e
Create Date: 2026-02-21 00:00:00.000000

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "d8f3b2a1c9e4"
down_revision = "c471c4f5179e"
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table("user", schema=None) as batch_op:
        batch_op.add_column(sa.Column("role", sa.String(length=20), nullable=True))

    op.execute("UPDATE user SET role = 'user' WHERE role IS NULL")
    op.execute("UPDATE user SET role = 'admin' WHERE id = 1")

    with op.batch_alter_table("user", schema=None) as batch_op:
        batch_op.alter_column("role", existing_type=sa.String(length=20), nullable=False)


def downgrade():
    with op.batch_alter_table("user", schema=None) as batch_op:
        batch_op.drop_column("role")
