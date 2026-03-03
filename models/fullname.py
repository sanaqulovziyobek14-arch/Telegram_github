from datetime import datetime

from sqlalchemy import String, ForeignKey, DateTime, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from models.base import Model , CreatedBaseModel


class User(CreatedBaseModel):
    first_name: Mapped[str] = mapped_column(String(255))
    last_name: Mapped[str] = mapped_column(String(255), nullable=True)
    phone: Mapped[str] = mapped_column(String(12))
    user_id: Mapped[int] = mapped_column(Integer)

    def __str__(self):
        return f"{self.id} - {self.first_name}"
