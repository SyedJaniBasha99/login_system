from werkzeug.security import generate_password_hash
from db_config import get_db_connection

conn = get_db_connection()
cursor = conn.cursor()

email = "jani@test.com"
password = "jani1234"

hashed = generate_password_hash(password)

cursor.execute(
    "INSERT INTO users (email, password) VALUES (%s, %s)",
    (email, hashed)
)

conn.commit()
cursor.close()
conn.close()

print("✅ Admin user created")