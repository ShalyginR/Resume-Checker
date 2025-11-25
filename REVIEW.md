# 📋 Code Review: Resume Checker API

**Оценка:** 7.5/10  
**Дата:** 25 ноября 2025

---

## ✅ Сильные стороны

1. **Современный стек** - FastAPI, SQLAlchemy, JWT, Pydantic
2. **Хорошая структура** - разделение на модули (models, schemas, api, services)
3. **Аутентификация** - JWT токены, роли пользователей
4. **Конфигурация** - использование Pydantic Settings
5. **Интересная идея** - AI анализ резюме и вакансий

---

## 🔴 Критические проблемы (TODO - исправить обязательно)

### 1. **КРИТИЧНО: Небезопасное хеширование паролей**
**Файл:** `src/core/security.py`, строка 11

```python
pwd_context = CryptContext(schemes=["md5_crypt"], deprecated="auto")
```

❌ **Проблема:** MD5 устарел и небезопасен! Легко взламывается.

✅ **Исправление:**
```python
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
```

---

### 2. **КРИТИЧНО: Hardcoded секретный ключ**
**Файл:** `src/core/config.py`, строка 10

```python
SECRET_KEY: str = "your-secret-key-change-in-production"
```

❌ **Проблема:** Захардкоженный ключ = уязвимость безопасности.

✅ **Исправление:** Создайте `.env`:
```bash
SECRET_KEY=сгенерируйте_длинный_случайный_ключ
OPENAI_API_KEY=ваш_ключ_openai
DATABASE_URL=sqlite:///./resume_checker.db
```

И измените:
```python
SECRET_KEY: str  # Без значения по умолчанию - обязательно из .env
```

---

### 3. **TODO: Отсутствует валидация входных данных**
**Файл:** `src/schemas/schemas.py`

❌ **Проблема:** Нет ограничений на длину, формат, содержание.

✅ **Исправление:**
```python
from pydantic import BaseModel, EmailStr, Field, validator

class UserLogin(BaseModel):
    email: EmailStr  # Автоматическая валидация email
    name: str = Field(..., min_length=2, max_length=100)
    password: str = Field(..., min_length=8, max_length=128)
    role: str = Field(default="user", pattern="^(user|admin|guest)$")
    
    @validator('password')
    def validate_password(cls, v):
        if not any(c.isupper() for c in v):
            raise ValueError('Password must contain uppercase')
        if not any(c.isdigit() for c in v):
            raise ValueError('Password must contain digit')
        return v
```

---

### 4. **TODO: SQL Injection риск через ORM**
**Файл:** `src/api/endpoints/resumes.py`

Хотя SQLAlchemy защищает, добавьте валидацию ID:

```python
@router.post("/{resume_id}/analyze/{vacancy_id}")
def analyze_resume_match(
    resume_id: int = Path(..., gt=0),  # Только положительные числа
    vacancy_id: int = Path(..., gt=0),
    # ...
):
```

---

### 5. **TODO: Отсутствует обработка ошибок загрузки файлов**
**Файл:** `src/api/endpoints/resumes.py`, строка 18

```python
content = await file.read()
content_text = content.decode('utf-8')  # Может упасть!
```

✅ **Исправление:**
```python
try:
    content = await file.read()
    
    # Проверка размера (макс 5MB)
    if len(content) > 5 * 1024 * 1024:
        raise HTTPException(400, "File too large (max 5MB)")
    
    # Проверка типа
    if file.content_type not in ['text/plain', 'application/pdf']:
        raise HTTPException(400, "Invalid file type")
    
    content_text = content.decode('utf-8')
except UnicodeDecodeError:
    raise HTTPException(400, "File encoding must be UTF-8")
except Exception as e:
    raise HTTPException(500, f"File processing error: {str(e)}")
```

---

### 6. **TODO: Заглушка вместо реального AI**
**Файл:** `src/services/ai_service.py`

Это заглушка с `random.randint()`. Для production нужен реальный OpenAI:

```python
import openai
from src.core.config import settings

def analyze_resume_match(resume_text: str, vacancy_description: str, 
                         vacancy_requirements: str) -> Tuple[float, str]:
    openai.api_key = settings.OPENAI_API_KEY
    
    prompt = f"""
    Проанализируй соответствие резюме вакансии:
    
    РЕЗЮМЕ:
    {resume_text}
    
    ВАКАНСИЯ:
    {vacancy_description}
    
    ТРЕБОВАНИЯ:
    {vacancy_requirements}
    
    Оцени в процентах (0-100) и дай краткий анализ.
    """
    
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )
    
    # Парсинг ответа...
```

---

### 7. **TODO: Нет логирования**

Добавьте в `src/main.py`:
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# В endpoints заменяйте print() на logger.info()
```

---

### 8. **TODO: База данных создаётся при каждом запуске**
**Файл:** `src/main.py`, строка 7

```python
Base.metadata.create_all(bind=engine)
```

❌ **Проблема:** При каждом запуске пересоздаются таблицы.

✅ **Используйте Alembic** (уже есть в зависимостях):
```bash
# Инициализация
alembic init alembic

# Создание миграции
alembic revision --autogenerate -m "Initial migration"

# Применение
alembic upgrade head
```

---

## 💡 Рекомендации (желательно)

### 1. Добавьте rate limiting
```python
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter

@router.post("/login")
@limiter.limit("5/minute")  # Максимум 5 попыток в минуту
def login(...):
```

### 2. Добавьте CORS для frontend
```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # В продакшене указать конкретные домены
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### 3. Создайте .gitignore
```
__pycache__/
*.py[cod]
*$py.class
*.so
.env
.venv
venv/
*.db
*.sqlite
.idea/
.vscode/
```

### 4. Добавьте тесты
```python
# tests/test_auth.py
def test_register_user(client):
    response = client.post("/auth/register", json={
        "email": "test@test.com",
        "name": "Test",
        "password": "Test123!",
        "role": "user"
    })
    assert response.status_code == 200
```

### 5. Используйте async/await последовательно
Сейчас смешаны sync и async функции. Лучше использовать async везде:
```python
@router.get("/", response_model=List[ResumeResponse])
async def get_resumes(  # async здесь
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
```

### 6. Добавьте пагинацию в ответы
```python
@router.get("/")
async def get_resumes(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    ...
):
    total = db.query(Resume).count()
    resumes = db.query(Resume).offset(skip).limit(limit).all()
    
    return {
        "items": resumes,
        "total": total,
        "skip": skip,
        "limit": limit
    }
```

---

## 📊 Детальная оценка

| Критерий | Балл | Комментарий |
|----------|------|-------------|
| Архитектура | 8/10 | Хорошая структура |
| Безопасность | 4/10 | MD5, hardcoded ключи |
| Функциональность | 7/10 | Работает, но AI - заглушка |
| Код качество | 7/10 | Чистый код, но нет валидации |
| Тестирование | 5/10 | Минимальные тесты |
| Документация | 8/10 | Хороший README |

**Общая оценка: 7.5/10**

---

## 🎯 Приоритеты исправлений

### Высокий (сделать немедленно):
1. ✅ Заменить MD5 на bcrypt
2. ✅ Убрать hardcoded SECRET_KEY
3. ✅ Добавить валидацию входных данных
4. ✅ Добавить обработку ошибок загрузки файлов

### Средний (желательно):
5. Реализовать реальный AI анализ
6. Добавить логирование
7. Настроить Alembic миграции
8. Добавить CORS

### Низкий (опционально):
9. Rate limiting
10. Расширить тесты
11. Async/await везде
12. Пагинация

---

## 🚀 Быстрый старт исправлений

```bash
# 1. Создайте .env файл
cat > .env << EOF
SECRET_KEY=$(openssl rand -hex 32)
DATABASE_URL=sqlite:///./resume_checker.db
OPENAI_API_KEY=your_key_here
EOF

# 2. Исправьте security.py
# Замените md5_crypt на bcrypt

# 3. Добавьте валидацию в schemas.py
# Используйте EmailStr и Field

# 4. Протестируйте
uvicorn src.main:app --reload
```

---

## 💬 Заключение

Хороший проект с интересной идеей! Основная проблема - **безопасность**: MD5 и hardcoded ключи нужно исправить обязательно. AI пока заглушка, но структура готова для интеграции OpenAI.

После исправления критических пунктов проект будет готов к использованию! 🎉

---

**Ревьюер:** GitHub Copilot  
**Стиль:** Конструктивный, фокус на безопасности
