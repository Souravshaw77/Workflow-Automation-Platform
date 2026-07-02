from datetime import datetime

from sqlalchemy import ForeignKey, Enum, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.extensions import db
from app.models.base import BaseModel
from app.models.enums import ExecutionStatus


class Execution(BaseModel, db.Model):

    __tablename__ = "executions"

    workflow_id: Mapped[int] = mapped_column(
        ForeignKey("workflows.id"),
        nullable=False,
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
    )

    status: Mapped[ExecutionStatus] = mapped_column(
        Enum(ExecutionStatus),
        default=ExecutionStatus.RUNNING,
        nullable=False,
    )

    started_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )

    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

    workflow = relationship(
        "Workflow",
        back_populates="executions",
    )

    user = relationship(
        "User",
        back_populates="executions",
    )
    logs = relationship(
    "ExecutionLog",
    back_populates="execution",
    cascade="all, delete-orphan",
)