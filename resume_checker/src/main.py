from fastapi import FastAPI
from src.db.session import engine, Base
from src.core.config import settings
from src.api.endpoints import auth, resumes, vacancies


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Resume Checker API")


app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(resumes.router, prefix="/resumes", tags=["resumes"]) 
app.include_router(vacancies.router, prefix="/vacancies", tags=["vacancies"])

@app.get("/")
def root():
    return {"message": "Resume Checker API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)