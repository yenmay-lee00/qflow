# Makes models a Python package
# Without this file, you would need to import like:
# from models.service import Service
# from models.ticket import Ticket
# After adding the exports in __init__.py, you can write:
# from models import Service, Ticket

from app.database import Base
from .service import Service 
from .ticket import Ticket

__all__ = ["Base", "Service", "Ticket"]