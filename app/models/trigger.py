from sqlalchemy import ForeignKey, Enum, JSON
from sqlalchemy.orm import mapped_column, Mapped

from app.extensions import db
from app.models.base import TimestampMixin
from app.models.enums import TriggerType


class Trigger(db.Model, TimestampMixin):

    __tablename__ = "triggers"

    id: Mapped[int] = mapped_column(primary_key=True)

    workflow_id: Mapped[int] = mapped_column(
        ForeignKey("workflows.id")
    )

    trigger_type: Mapped[TriggerType] = mapped_column(
        Enum(TriggerType)
    )

    configuration: Mapped[dict] = mapped_column(JSON)