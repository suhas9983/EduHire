import os
from flask import Flask, redirect
from config import Config
from extensions import db, login_manager
from models import Student, Job, Application, Company

from extensions import login_manager
from models.student import Student
from models.company import Company






# Blueprints
from routes.auth import auth_bp
from routes.student import student_bp
from routes.company import company_bp
from routes.admin import admin_bp
from routes.jobs import jobs_bp   # moved here

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "../frontend/templates"),
    static_folder=os.path.join(BASE_DIR, "../frontend/static")
)

app.config.from_object(Config)

# Initialize extensions
db.init_app(app)
login_manager.init_app(app)
login_manager.login_view = "auth.login"  # Redirect to login if not authenticated

# ----------------------------
# Flask-Login user loader
# ----------------------------



@login_manager.user_loader
def load_user(user_id):
    return Student.query.get(int(user_id)) or Company.query.get(int(user_id))

# ----------------------------
# Register blueprints
# ----------------------------
app.register_blueprint(auth_bp)
app.register_blueprint(student_bp)
app.register_blueprint(company_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(jobs_bp)

# ----------------------------
# Create tables if they don't exist
# ----------------------------
with app.app_context():
    db.create_all()
    print("Tables created successfully!")

# ----------------------------
# Home route
# ----------------------------
@app.route("/")
def home():
    return redirect("/auth/login")

# ----------------------------
# Run app
# ----------------------------
if __name__ == "__main__":
    app.run(debug=True)
