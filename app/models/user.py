from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship
from fastapi_users.db import SQLAlchemyBaseUserTable

from app.core.db import Base
from app.constants import MAX_EMEIL


class User(SQLAlchemyBaseUserTable[int], Base):
    __tablename__ = "user"

    id = Column(Integer, primary_key=True)
    email = Column(String(length=MAX_EMEIL), unique=True, index=True,
                   nullable=False)
    hashed_password = Column(String(length=1024), nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    is_superuser = Column(Boolean, default=False, nullable=False)
    is_verified = Column(Boolean, default=False, nullable=False)

    donations = relationship("Donation", back_populates="user")
