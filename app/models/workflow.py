from sqlalchemy import String, Enum, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.extensions import db
from app.models.base import BaseModel
from app.models.enums import WorkflowStatus


class Workflow(BaseModel, db.Model):

    __tablename__ = "workflows"

    name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    description: Mapped[str] = mapped_column(
        String(500),
        nullable=True,
    )

    status: Mapped[WorkflowStatus] = mapped_column(
        Enum(WorkflowStatus),
        default=WorkflowStatus.DRAFT,
        nullable=False,
    )

    organization_id: Mapped[int] = mapped_column(
        ForeignKey("organizations.id"),
        nullable=False,
    )

    created_by: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
    )

    organization = relationship(
        "Organization",
        back_populates="workflows",
    )

    creator = relationship(
        "User",
        back_populates="workflows",
    )

    executions = relationship(
        "Execution",
        back_populates="workflow",
        cascade="all, delete-orphan",
    )