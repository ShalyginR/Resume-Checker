from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from typing import List

from src.db.session import get_db
from src.models.models import User, Resume, Vacancy, ResumeMatch
from src.schemas.schemas import ResumeResponse, ResumeCreate
from src.core.security import get_current_user

router = APIRouter()

@router.post("/", response_model=ResumeResponse)
async def create_resume(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # TODO: Заменить print() на logging.logger
    print(f" Загружаем файл: {file.filename}")
    
    # TODO: КРИТИЧНО! Отсутствует обработка ошибок и валидация файла
    # Нужно: проверка размера, типа, encoding
    # См. REVIEW.md секция "Критические проблемы" пункт 5
    # Читаем содержимое файла
    content = await file.read()
    content_text = content.decode('utf-8')  # Может упасть с UnicodeDecodeError!
    
    print(f" Содержимое файла: {content_text[:100]}...")  # ← И эту
    
    db_resume = Resume(
        user_id=current_user.id,
        file_name=file.filename,
        content=content_text
    )
    db.add(db_resume)
    db.commit()
    db.refresh(db_resume)
    return db_resume

@router.get("/", response_model=List[ResumeResponse])
def get_resumes(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role == "admin":
        resumes = db.query(Resume).offset(skip).limit(limit).all()
    else:
        resumes = db.query(Resume).filter(Resume.user_id == current_user.id).offset(skip).limit(limit).all()
    return resumes

@router.post("/{resume_id}/analyze/{vacancy_id}")
def analyze_resume_match(
    resume_id: int,
    vacancy_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Анализирует совпадение резюме с вакансией через AI
    """
    # Получаем резюме и вакансию из БД
    resume = db.query(Resume).filter(Resume.id == resume_id).first()
    vacancy = db.query(Vacancy).filter(Vacancy.id == vacancy_id).first()  # ← Теперь Vacancy импортирован
    
    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")
    if not vacancy:
        raise HTTPException(status_code=404, detail="Vacancy not found")
    
    # Анализируем совпадение через AI
    from src.services.ai_service import analyze_resume_match
    match_percentage, analysis = analyze_resume_match(
        resume.content or "",
        vacancy.description,
        vacancy.requirements or ""
    )
    
    # Сохраняем результат анализа в БД
    match_record = ResumeMatch(  # ← ResumeMatch тоже импортирован
        resume_id=resume_id,
        vacancy_id=vacancy_id,
        match_percentage=match_percentage,
        analysis_result=analysis
    )
    db.add(match_record)
    db.commit()
    db.refresh(match_record)
    
    return {
        "resume_id": resume_id,
        "vacancy_id": vacancy_id,
        "match_percentage": match_percentage,
        "analysis": analysis,
        "match_id": match_record.id
    }