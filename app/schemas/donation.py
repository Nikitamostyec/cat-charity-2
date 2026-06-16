from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict
from pydantic.types import PositiveInt


class DonationBase(BaseModel):
    comment: Optional[str] = None
    full_amount: PositiveInt


class DonationCreate(DonationBase):
    model_config = ConfigDict(extra="forbid")


class DonationCreateResponse(BaseModel):
    id: int
    full_amount: int
    comment: Optional[str] = None
    create_date: datetime

    model_config = ConfigDict(from_attributes=True)


class DonationDB(DonationBase):
    id: int
    user_id: int
    invested_amount: int
    fully_invested: bool
    create_date: datetime
    close_date: Optional[datetime]

    model_config = ConfigDict(from_attributes=True)


class DonationForUser(BaseModel):
    id: int
    full_amount: int
    comment: Optional[str] = None
    create_date: datetime

    model_config = ConfigDict(from_attributes=True)