import sqlite3

# BD коннект
conn = sqlite3.connect('resume_checker.db')
cursor = conn.cursor()

# Мзменил роль на admin
cursor.execute("UPDATE users SET role = 'admin' WHERE email = 'newuser@test.com'")
conn.commit()


cursor.execute("SELECT email, role FROM users WHERE email = 'newuser@test.com'")
user = cursor.fetchone()
print(f"✅ {user[0]} теперь {user[1]}!")

conn.close()