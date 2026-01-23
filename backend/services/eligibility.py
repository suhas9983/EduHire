# def check_eligibility(student, job):
#     """
#     student: Student object
#     job: Job object

#     Returns:
#         True if eligible
#         False if not eligible
#     """

#     # Convert comma-separated skills to lists
#     student_skills = [s.strip().lower() for s in student.skills.split(",")]
#     job_skills = [s.strip().lower() for s in job.skills_required.split(",")]

#     # Count matching skills
#     matched_skills = set(student_skills).intersection(set(job_skills))

#     # Rule 1: At least 1 skill must match
#     if len(matched_skills) == 0:
#         return False

#     # Rule 2: Branch-based rule (optional)
#     if job.eligibility:
#         allowed_branches = [b.strip().lower() for b in job.eligibility.split(",")]
#         if student.branch.lower() not in allowed_branches:
#             return False

#     return True

def check_eligibility(student, job):
    if job.min_cgpa is not None:
        if student.cgpa < job.min_cgpa:
            return False


