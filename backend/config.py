import os

class Config:
    SECRET_KEY = "eduhire_secret_key"
    SQLALCHEMY_DATABASE_URI = "postgresql://postgres:123213@localhost:5433/eduhire"
    SQLALCHEMY_TRACK_MODIFICATIONS = False



