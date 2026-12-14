from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String,Boolean, DateTime, ForeignKey, Column
from datetime import datetime, timezone
from app.database.base import Base

class User(Base):
    __tablename__ = "users"

    # 여기에 컬럼 작성
    user_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )
    username: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False
    )
    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )
    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False
    )
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )
    role_id = Column(Integer, ForeignKey("roles.role_id"), nullable=True)

    role = relationship("Role", back_populates="users")