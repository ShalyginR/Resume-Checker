from src.db.session import SessionLocal
from src.models.models import User
from src.core.security import get_password_hash

db = SessionLocal()

# Создаем админа напрямую в БД
admin = User(
    email="superadmin@test.com",
    name="Super Admin", 
    hashed_password=get_password_hash("admin123"),
    role="admin"
)

db.add(admin)
db.commit()
db.close()

print("✅ Админ создан! Логин: superadmin@test.com, Пароль: admin123")