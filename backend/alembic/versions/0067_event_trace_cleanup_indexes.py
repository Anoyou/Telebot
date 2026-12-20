"""为 event_trace 清理任务添加 started_at 与部分索引，避免全表扫描。

Revision ID: 0067
Revises: 0066
Create Date: 2026-12-20
"""

from __future__ import annotations

import sqlalchemy as sa

from alembic import op

revision = "0067"
down_revision = "0066"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_index(
        "ix_event_trace_started_at",
        "event_trace",
        ["started_at"],
        unique=False,
    )
    op.create_index(
        "ix_event_trace_payload_active_started",
        "event_trace",
        ["started_at"],
        unique=False,
        postgresql_where=sa.text(
            "payload_snapshot IS NOT NULL AND CAST(payload_snapshot AS VARCHAR) != 'null'"
        ),
        sqlite_where=sa.text(
            "payload_snapshot IS NOT NULL AND CAST(payload_snapshot AS VARCHAR) != 'null'"
        ),
    )
    op.create_index(
        "ix_event_trace_native_raw_stored_started",
        "event_trace",
        ["started_at"],
        unique=False,
        postgresql_where=sa.text(
            "CAST((native_raw_meta ->> 'stored_in_trace') AS BOOLEAN) IS true"
        ),
        sqlite_where=sa.text(
            "CAST(JSON_EXTRACT(native_raw_meta, '$.\"stored_in_trace\"') AS BOOLEAN) IS 1"
        ),
    )


def downgrade() -> None:
    op.drop_index("ix_event_trace_native_raw_stored_started", table_name="event_trace")
    op.drop_index("ix_event_trace_payload_active_started", table_name="event_trace")
    op.drop_index("ix_event_trace_started_at", table_name="event_trace")
