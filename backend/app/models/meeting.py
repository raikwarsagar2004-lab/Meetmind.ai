from sqlalchemy import ForeignKey
from sqlalchemy import String
from sqlalchemy import Text

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.db.base import Base


class Meeting(Base):
    __tablename__ = "meetings"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    title: Mapped[str] = mapped_column(
        String(255)
    )

    raw_text: Mapped[str] = mapped_column(
        Text()
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey(
            "users.id",
            ondelete="CASCADE",
        )
    )

    user: Mapped["User"] = relationship(
        "User",
        back_populates="meetings"
    )

    chunks = relationship(
        "Chunk",
        back_populates="meeting",
        cascade="all, delete-orphan",
    )