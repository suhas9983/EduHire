from extensions import db
from flask_login import UserMixin

class Company(UserMixin, db.Model):
    __tablename__ = "companies"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150))
    email = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(200))
    location = db.Column(db.String(100))
