from alembic import op
import sqlalchemy as sa

revision = '20230612_001_init'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table('users',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('user_id', sa.String(length=64), nullable=False, unique=True),
        sa.Column('name', sa.String(length=128)),
        sa.Column('role', sa.String(length=32), nullable=False),
        sa.Column('email', sa.String(length=128), nullable=False, unique=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column('updated_at', sa.DateTime(timezone=True), onupdate=sa.func.now())
    )
    op.create_index('ix_users_user_id', 'users', ['user_id'])

    op.create_table('cases',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('case_id', sa.String(length=64), nullable=False, unique=True),
        sa.Column('status', sa.String(length=32), nullable=False),
        sa.Column('confidence', sa.Float(), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column('updated_at', sa.DateTime(timezone=True), onupdate=sa.func.now()),
        sa.Column('handled_by', sa.String(length=64)),
        sa.Column('escalation_id', sa.String(length=64), nullable=True),
    )
    op.create_index('ix_cases_case_id', 'cases', ['case_id'])

    op.create_table('escalations',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('escalation_id', sa.String(length=64), nullable=False, unique=True),
        sa.Column('reason', sa.String(length=256)),
        sa.Column('status', sa.String(length=32)),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column('resolved_at', sa.DateTime(timezone=True), nullable=True)
    )
    op.create_index('ix_escalations_escalation_id', 'escalations', ['escalation_id'])

    op.create_table('logs',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('log_id', sa.String(length=64), nullable=False, unique=True),
        sa.Column('event_type', sa.String(length=64), nullable=False),
        sa.Column('time', sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column('details', sa.Text(), nullable=False),
        sa.Column('case_id', sa.String(length=64), sa.ForeignKey('cases.case_id'), nullable=True),
        sa.Column('actor', sa.String(length=64), nullable=True)
    )
    op.create_index('ix_logs_log_id', 'logs', ['log_id'])

def downgrade():
    op.drop_index('ix_logs_log_id', table_name='logs')
    op.drop_table('logs')
    op.drop_index('ix_escalations_escalation_id', table_name='escalations')
    op.drop_table('escalations')
    op.drop_index('ix_cases_case_id', table_name='cases')
    op.drop_table('cases')
    op.drop_index('ix_users_user_id', table_name='users')
    op.drop_table('users')
