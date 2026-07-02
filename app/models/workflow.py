from sqlalchemy import (
    String,
    Text,
    Integer,
    Enum,
    ForeignKey,
)

from sqlalchemy.dialects.mysql import JSON

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.extensions import db
from app.models.base import BaseModel
from app.models.enums import (
    WorkflowStatus,
    TriggerType,
)


class Workflow(BaseModel, db.Model):

    __tablename__ = "workflows"

    organization_id: Mapped[int] = mapped_column(
        ForeignKey("organizations.id"),
        nullable=False,
    )

    created_by: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
    )

    name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    description: Mapped[str | None] = mapped_column(
        Text,
    )

    status: Mapped[WorkflowStatus] = mapped_column(
        Enum(WorkflowStatus),
        default=WorkflowStatus.DRAFT,
        nullable=False,
    )

    trigger_type: Mapped[TriggerType] = mapped_column(
        Enum(TriggerType),
        default=TriggerType.MANUAL,
        nullable=False,
    )

    workflow_definition: Mapped[dict] = mapped_column(
        JSON,
        nullable=False,
        default=dict,
    )

    version: Mapped[int] = mapped_column(
        Integer,
        default=1,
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
    

    def __repr__(self):
        return f"<Workflow {self.name}>"