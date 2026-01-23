from extensions import db

class Job(db.Model):
    __tablename__ = "jobs"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150))
    description = db.Column(db.Text)
    required_skills = db.Column(db.Text)
    min_cgpa = db.Column(db.Float)
    company_id = db.Column(db.Integer, db.ForeignKey("companies.id"))
