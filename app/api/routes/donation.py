from datetime import datetime

from fastapi import APIRouter
from sqlalchemy import select

from app.api.deps import SessionDep, CurrentUser, CurrentSuperuser
from app.crud import donation_crud, charity_project_crud
from app.models.donation import Donation
from app.schemas.donation import (DonationCreate,
                                  DonationCreateResponse,
                                  DonationDB,
                                  DonationForUser)
from app.services.investment import invest_funds

router = APIRouter(prefix="/donation", tags=["Пожертвования"])


@router.get("/", response_model=list[DonationDB])
async def get_all_donations(session: SessionDep, user: CurrentSuperuser):
    return await donation_crud.get_all(session)


@router.get("/my", response_model=list[DonationForUser])
async def get_my_donations(session: SessionDep, user: CurrentUser):
    result = await session.execute(
        select(Donation).where(Donation.user_id == user.id)
    )
    return list(result.scalars().all())


@router.post("/", response_model=DonationCreateResponse)
async def create_donation(
    donation_in: DonationCreate,
    session: SessionDep,
    user: CurrentUser
):
    donation_data = {
        **donation_in.model_dump(),
        "create_date": datetime.now(),
        "user_id": user.id
    }
    donation = await donation_crud.create(session, donation_data)

    open_projects = await charity_project_crud.get_uninvested(session)
    uninvested_donations = await donation_crud.get_uninvested(session)

    updated_projects, updated_donations = invest_funds(open_projects,
                                                       uninvested_donations)

    for project in updated_projects:
        session.add(project)
    for don in updated_donations:
        session.add(don)

    await session.commit()
    await session.refresh(donation)
    return donation
