from flask import render_template, redirect, url_for, request, flash
from flask_login import current_user
from utils import create_dashboard_blueprint
from models import Student, Job, Application
from extensions import db
from services.eligibility import check_eligibility
from services.recommender import recommend_jobs

# =========================================================
# Blueprint
# =========================================================
student_bp = create_dashboard_blueprint(
    name="student",
    url_prefix="/student",
    template_file="student_dashboard.html",
    login_required_enabled=False
)

# =========================================================
# Helper
# =========================================================
def get_logged_in_student():
    try:
        if current_user.is_authenticated:
            return current_user
    except:
        pass
    return Student.query.first()

# =========================================================
# Dashboard
# =========================================================
@student_bp.route("/")
def dashboard():
    return render_template("student/student_dashboard.html")

# =========================================================
# View Jobs
# =========================================================
@student_bp.route("/jobs")
def view_jobs():
    jobs = Job.query.all()
    return render_template("student/jobs.html", jobs=jobs)

# =========================================================
# Recommended Jobs
# =========================================================
@student_bp.route("/recommended")
def recommended_jobs():
    student = get_logged_in_student()
    all_jobs = Job.query.all()

    if not student:
        flash("No student found", "danger")
        return redirect(url_for("student.view_jobs"))

    recommended = recommend_jobs(student, all_jobs)
    return render_template("student/recommended.html", jobs=recommended)

# =========================================================
# Apply Job
# =========================================================
@student_bp.route("/apply/<int:job_id>")
def apply_job(job_id):
    student = get_logged_in_student()
    job = Job.query.get_or_404(job_id)

    if not student:
        flash("No student found", "danger")
        return redirect(url_for("student.view_jobs"))

    if not check_eligibility(student, job):
        flash("You are not eligible", "danger")
        return redirect(url_for("student.view_jobs"))

    existing = Application.query.filter_by(
        student_id=student.id,
        job_id=job.id
    ).first()

    if existing:
        flash("Already applied", "warning")
        return redirect(url_for("student.applications"))

    application = Application(
        student_id=student.id,
        job_id=job.id,
        status="Applied"
    )
    db.session.add(application)
    db.session.commit()

    flash("Applied successfully", "success")
    return redirect(url_for("student.applications"))

# =========================================================
# Applications
# =========================================================
@student_bp.route("/applications")
def applications():
    student = get_logged_in_student()

    if not student:
        flash("No student found", "danger")
        return redirect(url_for("student.view_jobs"))

    applications = Application.query.filter_by(student_id=student.id).all()
    return render_template("student/applications.html", applications=applications)

# =========================================================
# Filter Applications by Status
# =========================================================
@student_bp.route("/applications/status/<status>")
def applications_by_status(status):
    student = get_logged_in_student()
    apps = Application.query.filter_by(
        student_id=student.id,
        status=status
    ).all()

    return render_template("student/applications.html", applications=apps)

# =========================================================
# Profile
# =========================================================
@student_bp.route("/profile", methods=["GET", "POST"])
def profile():
    student = get_logged_in_student()

    if not student:
        flash("No student found", "danger")
        return redirect(url_for("student.dashboard"))

    if request.method == "POST":
        student.name = request.form.get("name")
        student.branch = request.form.get("branch")
        student.skills = request.form.get("skills")

        db.session.commit()
        flash("Profile updated successfully", "success")
        return redirect(url_for("student.profile"))

    return render_template("student/profile.html", student=student)

# =========================================================
# Skill Progress
# =========================================================
@student_bp.route("/skill-progress")
def skill_progress():
    student = get_logged_in_student()
    skills = []

    if student and student.skills:
        skills = student.skills.split(",")

    return render_template("student/skill_progress.html", skills=skills)

# =========================================================
# Analytics
# =========================================================
@student_bp.route("/analytics")
def analytics():
    student = get_logged_in_student()

    total_apps = Application.query.filter_by(student_id=student.id).count()
    shortlisted = Application.query.filter_by(student_id=student.id, status="Shortlisted").count()
    rejected = Application.query.filter_by(student_id=student.id, status="Rejected").count()

    return render_template(
        "student/analytics.html",
        total_apps=total_apps,
        shortlisted=shortlisted,
        rejected=rejected
    )
