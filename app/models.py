from sqlalchemy import Integer, String, Boolean
from sqlalchemy.orm import Mapped, mapped_column
from database import Base

class Todo(Base):
    __tablename__ = "todos"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[int] = mapped_column(String, index=True)
    description: Mapped[int] = mapped_column(String, nullable=True)
    completed: Mapped[int] = mapped_column(Boolean, default=False)


