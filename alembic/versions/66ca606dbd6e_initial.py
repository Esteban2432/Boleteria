"""initial

Revision ID: 66ca606dbd6e
Revises: 
Create Date: 2026-05-08 00:00:00.000000
"""

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '66ca606dbd6e'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
	op.create_table(
		'events',
		sa.Column('id', sa.Integer(), primary_key=True, nullable=False),
		sa.Column('name', sa.String(length=150), nullable=False),
		sa.Column('description', sa.Text(), nullable=True),
		sa.Column('event_date', sa.Date(), nullable=False),
		sa.Column('total_seats', sa.Integer(), nullable=False),
		sa.Column('sold_seats', sa.Integer(), nullable=False, server_default='0'),
		sa.Column('created_at', sa.DateTime(), nullable=True),
		sa.Column('updated_at', sa.DateTime(), nullable=True),
	)

	op.create_table(
		'sales',
		sa.Column('id', sa.Integer(), primary_key=True, nullable=False),
		sa.Column('event_id', sa.Integer(), sa.ForeignKey('events.id'), nullable=False),
		sa.Column('quantity', sa.Integer(), nullable=False),
		sa.Column('status', sa.String(length=20), nullable=False, server_default='sold'),
		sa.Column('created_at', sa.DateTime(), nullable=True),
	)


def downgrade():
	op.drop_table('sales')
	op.drop_table('events')
