from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import current_user, login_required
from extensions import db
from models.job import Job
from models.application import Application

jobs_bp = Blueprint(
    "jobs",
    __name__,
    url_prefix="/jobs"
)

# -----------------------------
# Company: Post Job
# -----------------------------
@jobs_bp.route("/post", methods=["GET", "POST"])
@login_required
def post_job():
    if request.method == "POST":
        try:
            title = request.form.get("title")
            description = request.form.get("description")
            skills = request.form.get("skills")
            min_cgpa = request.form.get("min_cgpa")

            job = Job(
                title=title,
                description=description,
                required_skills=skills,
                min_cgpa=min_cgpa,
                company_id=current_user.id   # ✅ FIX
            )

            db.session.add(job)
            db.session.commit()

            flash("Job posted successfully!", "success")
            return redirect(url_for("jobs.list_jobs"))

        except Exception as e:
            db.session.rollback()
            print("❌ ERROR posting job:", e)
            flash("Error posting job", "danger")

    return render_template("student/post_job.html")



# -----------------------------
# Student: List Jobs
# -----------------------------
@jobs_bp.route("/list")
@login_required
def list_jobs():
    jobs = Job.query.all()
    return render_template("student/jobs.html", jobs=jobs)


# -----------------------------
# Student: Apply Job
# -----------------------------
@jobs_bp.route("/apply/<int:job_id>")
@login_required
def apply_job(job_id):
    print("🔥 APPLY ROUTE HIT")
    print("User:", current_user)
    print("User ID:", current_user.id)

    try:
        student_id = current_user.id

        existing = Application.query.filter_by(
            student_id=student_id,
            job_id=job_id
        ).first()

        if existing:
            flash("You have already applied!", "warning")
            return redirect(url_for("jobs.list_jobs"))

        application = Application(
            student_id=student_id,
            job_id=job_id,
            status="Applied"
        )

        db.session.add(application)
        db.session.commit()

        print("✅ APPLICATION SAVED:", application.id)
        flash("Applied successfully!", "success")

    except Exception as e:
        db.session.rollback()
        print("❌ ERROR saving application:", e)
        flash("Apply failed", "danger")

    return redirect(url_for("jobs.applications"))


# -----------------------------
# Student: View Applications
# -----------------------------
@jobs_bp.route("/applications")
@login_required
def applications():
    student_id = current_user.id
    apps = Application.query.filter_by(student_id=student_id).all()
    return render_template("student/applications.html", applications=apps)
