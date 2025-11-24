# Resume Checker API

AI-powered система анализа резюме и вакансий с автоматическим определением соответствия.

## 🚀 Быстрый старт

### Установка
```bash
# Клонируйте репозиторий
git clone <your-repo>
cd resume_checker

# Создайте виртуальное окружение
python -m venv venv
venv\Scripts\activate  # Windows

# Установите зависимости
pip install -r requirements.txt

# Запустите приложение
uvicorn src.main:app --reload

Доступ к API
Swagger UI: http://127.0.0.1:8000/docs

API URL: http://127.0.0.1:8000

📋 Функциональность
🔐 Аутентификация
Регистрация пользователей

JWT авторизация

Роли: пользователь, администратор

📄 Управление резюме
Загрузка резюме (текст/файлы)

Просмотр истории резюме

AI анализ соответствия вакансиям

💼 Управление вакансиями
Создание вакансий (администраторы)

Просмотр активных вакансий

Сравнение с резюме

🤖 AI Анализ
Автоматический анализ соответствия

Расчет процента совпадения

Детальный отчет по навыкам

🛠️ Примеры запросов
Регистрация пользователя
bash
curl -X POST "http://127.0.0.1:8000/auth/register" \\
  -H "Content-Type: application/json" \\
  -d '{
    "email": "user@example.com",
    "name": "Иван Иванов",
    "password": "password123",
    "role": "user"
  }'

Создание вакансии (требует админ права)

bash
curl -X POST "http://127.0.0.1:8000/vacancies/" \\
  -H "Authorization: Bearer <your_token>" \\
  -H "Content-Type: application/json" \\
  -d '{
    "title": "Python Developer",
    "description": "Разработка backend на FastAPI",
    "requirements": "Python, FastAPI, SQL, Docker"
  }'

Анализ резюме

bash
curl -X POST "http://127.0.0.1:8000/resumes/1/analyze/1" \\
  -H "Authorization: Bearer <your_token>"

🗂️ Структура проекта
text
src/
├── models/          # SQLAlchemy модели
├── schemas/         # Pydantic схемы
├── api/endpoints/   # API эндпоинты
├── core/           # Конфигурация и безопасность
├── services/       # Бизнес-логика (AI, email)
└── db/            # Настройки базы данных

🧪 Запуск тестов
bash
python tests/test_final.py