from sqlalchemy import Column, String, Text, Integer, CheckConstraint
from app.models.base import BaseModel


class CharityProject(BaseModel):
    __tablename__ = "charityproject"

    name = Column(String(100), unique=True, nullable=False)
    description = Column(Text, nullable=False)
    full_amount = Column(Integer, nullable=False)

    __table_args__ = (
        CheckConstraint('invested_amount >= 0', name='check_invested_amount_positive'),
        CheckConstraint('full_amount >= invested_amount', name='check_full_amount_ge_invested'),
    )

    def __repr__(self) -> str:
        return f"<CharityProject(id={self.id}, name={self.name}, full_amount={self.full_amount})>"