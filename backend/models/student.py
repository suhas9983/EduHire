from extensions import db
from flask_login import UserMixin
from extensions import login_manager

class Student(UserMixin, db.Model):
    __tablename__ = "students"
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True)
    password = db.Column(db.String(200))
    name = db.Column(db.String(100))
    branch = db.Column(db.String(100))
    skills = db.Column(db.Text)
    cgpa = db.Column(db.Float)

@login_manager.user_loader
def load_user(user_id):
    return Student.query.get(int(user_id))
