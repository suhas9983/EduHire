# import os

# class Config:
#     SECRET_KEY = "eduhire_secret_key"
#     SQLALCHEMY_DATABASE_URI = "postgresql://postgres:123213@localhost:5433/eduhire"
#     SQLALCHEMY_TRACK_MODIFICATIONS = False



import os

DATABASE_URL = os.environ.get("DATABASE_URL")

if DATABASE_URL and DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace(
        "postgres://",
        "postgresql://",
        1
    )

SQLALCHEMY_DATABASE_URI = DATABASE_URL or "sqlite:///eduhire.db"
SQLALCHEMY_TRACK_MODIFICATIONS = False
