from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from src.db.session import get_db
from src.models.models import User, Vacancy
from src.schemas.schemas import VacancyResponse, VacancyCreate
from src.core.security import get_current_user, get_current_admin_user

router = APIRouter()

@router.post("/", response_model=VacancyResponse)
def create_vacancy(
    vacancy: VacancyCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    db_vacancy = Vacancy(
        title=vacancy.title,
        description=vacancy.description,
        requirements=vacancy.requirements,
        created_by=current_user.id
    )
    db.add(db_vacancy)
    db.commit()
    db.refresh(db_vacancy)
    return db_vacancy

@router.get("/", response_model=List[VacancyResponse])
def get_vacancies(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    vacancies = db.query(Vacancy).filter(Vacancy.is_active == True).offset(skip).limit(limit).all()
    return vacancies

@router.get("/{vacancy_id}", response_model=VacancyResponse)
def get_vacancy(
    vacancy_id: int,
    db: Session = Depends(get_db)
):
    vacancy = db.query(Vacancy).filter(Vacancy.id == vacancy_id).first()
    if not vacancy:
        raise HTTPException(status_code=404, detail="Vacancy not found")
    return vacancy