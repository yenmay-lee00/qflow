from sqlalchemy import (
    ForeignKey,
    Integer,
    String
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base

class Ticket(Base):
    __tablename__ = "tickets"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String)

    service_id: Mapped[int] = mapped_column(
        ForeignKey("services.id")
    )

    # Many tickets to one service, allow ticket.service
    # Every future Ticket OBJECT will have an attribute called .service
    service: Mapped["Service"] = relationship(
        back_populates="tickets"
    )