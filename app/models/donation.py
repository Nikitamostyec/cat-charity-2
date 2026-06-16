from sqlalchemy import Column, String, Integer, ForeignKey, CheckConstraint
from sqlalchemy.orm import relationship

from app.models.base import BaseModel


class Donation(BaseModel):
    __tablename__ = "donation"

    comment = Column(String, nullable=True)
    full_amount = Column(Integer, nullable=False)
    user_id = Column(Integer, ForeignKey("user.id"), nullable=False)

    user = relationship("User", back_populates="donations")

    __table_args__ = (
        CheckConstraint('invested_amount >= 0',
                        name='check_invested_amount_positive'),
        CheckConstraint('full_amount >= invested_amount',
                        name='check_full_amount_ge_invested'),
    )

    def __repr__(self) -> str:
        return f"<Donation(id={self.id}, user_id={self.user_id}"