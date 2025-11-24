from src.db.session import SessionLocal
from src.models.models import User
from src.core.security import get_password_hash, create_access_token
from datetime import timedelta

db = SessionLocal()

# Удалял старых юзеров чтобы избежать конфликта
db.query(User).delete()
db.commit()

# Создаем нового админа
admin = User(
    email="admin@test.com",
    name="Admin",
    hashed_password=get_password_hash("admin123"),
    role="admin"
)
db.add(admin)
db.commit()

# Генерация нового токена
token = create_access_token(
    data={"sub": "admin@test.com"}, 
    expires_delta=timedelta(days=30)
)

print("Новый админ создан!")
print("Email: admin@test.com")
print("Password: admin123")
print(f"Token: {token}")

db.close()