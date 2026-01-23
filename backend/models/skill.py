from extensions import db

class Skill(db.Model):
    __tablename__ = "skills"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    level = db.Column(db.String(50))  # Beginner, Intermediate, Advanced
    student_id = db.Column(db.Integer, db.ForeignKey("students.id"))
