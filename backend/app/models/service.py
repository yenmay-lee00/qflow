from sqlalchemy import (
    Boolean,
    Integer,
    String
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base

class Service(Base):
    __tablename__ = "services"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    # One service to many tickets, creates service.tickets
    # Every future Service OBJECT will have an attribute called .tickets
    tickets: Mapped[list["Ticket"]] = relationship(back_populates="service")