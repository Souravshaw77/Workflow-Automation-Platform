from datetime import datetime

from sqlalchemy import String, Boolean, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.extensions import db
from app.models.base import BaseModel


class User(BaseModel, db.Model):

    __tablename__ = "users"

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        index=True,
        nullable=False
    )

    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

    is_verified: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
    )

    last_login: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True
    )


    workflows = relationship(
        "Workflow",
        back_populates="creator"
    )

    executions = relationship(
        "Execution",
        back_populates="user"
    )
    owned_organization = relationship(
        "Organization",
        back_populates="owner",
        uselist=False,
        foreign_keys="Organization.owner_id",
    )

    organization_memberships = relationship(
    "OrganizationMember",
    back_populates="user",
    cascade="all, delete-orphan",
    )

    def __repr__(self):
        return f"<User {self.email}>"