from flask import Blueprint, render_template, request, redirect, url_for, flash
from extensions import db, login_manager
from models.student import Student
from models.company import Company
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, logout_user, login_required

auth_bp = Blueprint(
    "auth",
    __name__,
    url_prefix="/auth",
    template_folder="../../frontend/templates"
)


# ==========================
# User loader for Flask-Login
# ==========================
@login_manager.user_loader
def load_user(user_id):
    # Try loading from students first, then companies
    user = Student.query.get(int(user_id))
    if not user:
        user = Company.query.get(int(user_id))
    return user

# ==========================
# Register
# ==========================
@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        role = request.form.get("role")
        name = request.form.get("name")
        email = request.form.get("email")
        password_input = request.form.get("password")

        if not role or not name or not email or not password_input:
            flash("All fields are required!")
            return redirect(url_for("auth.register"))

        password = generate_password_hash(password_input)

        if role.lower() == "student":
            branch = request.form.get("branch")
            skills = request.form.get("skills")
            cgpa = request.form.get("cgpa")
            cgpa = float(cgpa) if cgpa else None

            user = Student(
                name=name,
                email=email,
                password=password,
                branch=branch,
                skills=skills,
                cgpa=cgpa
            )
        else:  # company
            location = request.form.get("location")
            user = Company(
                name=name,
                email=email,
                password=password,
                location=location
            )

        db.session.add(user)
        db.session.commit()
        flash("Registration successful!")
        return redirect(url_for("auth.login"))

    return render_template("register.html")

# ==========================
# Login
# ==========================
@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        role = request.form.get("role")
        email = request.form.get("email")
        password_input = request.form.get("password")

        if not role or not email or not password_input:
            flash("All fields are required!")
            return redirect(url_for("auth.login"))

        if role.lower() == "student":
            user = Student.query.filter_by(email=email).first()
        else:
            user = Company.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password_input):
            login_user(user)  # ✅ THIS IS THE FIX
            if role.lower() == "student":
                return redirect("/student/dashboard")
            else:
                return redirect("/company/dashboard")

        flash("Invalid credentials!")
        return redirect(url_for("auth.login"))

    return render_template("login.html")

# ==========================
# Logout
# ==========================
@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Logged out successfully!")
    return redirect(url_for("auth.login"))
