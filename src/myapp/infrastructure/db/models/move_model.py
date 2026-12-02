"""Provide application functionality."""

import datetime as dt
from typing import TYPE_CHECKING

from sqlalchemy import Column, DateTime, ForeignKey, Integer
from sqlalchemy.orm import Mapped, relationship

from src.myapp.infrastructure.db.base import Base

if TYPE_CHECKING:
    from src.myapp.infrastructure.db import Game, User


class Move(Base):
    """Represent a domain component."""

    __tablename__ = "moves"

    id: Mapped[int] = Column(Integer, unique=True, autoincrement=True, primary_key=True)
    user_id: Mapped[int] = Column(Integer, ForeignKey("users.id"))
    game_id: Mapped[int] = Column(Integer, ForeignKey("games.id"))
    move_number: Mapped[int] = Column(Integer)
    played_at: Mapped[dt.datetime] = Column(DateTime, default=dt.datetime.now)

    user: Mapped[User] = relationship(back_populates="moves")
    game: Mapped[Game] = relationship(back_populates="moves")
