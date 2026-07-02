from datetime import datetime

from sqlalchemy import (
    String,
    Text,
    DateTime,
    ForeignKey,
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.extensions import db
from app.models.base import BaseModel


class ExecutionLog(BaseModel, db.Model):

    __tablename__ = "execution_logs"

    execution_id: Mapped[int] = mapped_column(
        ForeignKey("executions.id"),
        nullable=False,
    )

    node_id: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    node_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )

    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    output: Mapped[str | None] = mapped_column(
        Text,
    )

    error: Mapped[str | None] = mapped_column(
        Text,
    )

    started_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )

    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime,
    )

    execution = relationship(
        "Execution",
        back_populates="logs",
    )