import os
from dotenv import load_dotenv


load_dotenv()

db_host = os.getenv("DB_HOST")
db_user = os.getenv("DB_USER")
db_password = os.getenv("DB_PASSWORD")
db_port = os.getenv("DB_PORT", 5432)

if not db_password:
    raise ValueError("DB password is missing")

else:
    print("Database Configuration loaded successfully")


