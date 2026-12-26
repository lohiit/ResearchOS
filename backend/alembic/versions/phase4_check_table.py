"""Create a small table to verify the Phase 4 migration setup."""

from alembic import op
import sqlalchemy as sa


revision = "phase4_check_table"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "phase4_check",
        sa.Column("id", sa.Integer(), primary_key=True),
    )


def downgrade() -> None:
    op.drop_table("phase4_check")
