# def recommend_jobs(student, jobs):
#     """
#     student: Student object
#     jobs: List of Job objects

#     Returns:
#         Sorted list of jobs based on match score
#     """

#     recommendations = []

#     student_skills = [s.strip().lower() for s in student.skills.split(",")]
#     student_branch = student.branch.lower()

#     for job in jobs:
#         score = 0
#         job_skills = [s.strip().lower() for s in job.skills_required.split(",")]

#         # Skill matching
#         for skill in student_skills:
#             if skill in job_skills:
#                 score += 2

#         # Branch matching (optional)
#         if job.eligibility:
#             allowed_branches = [b.strip().lower() for b in job.eligibility.split(",")]
#             if student_branch in allowed_branches:
#                 score += 1

#         recommendations.append((job, score))

#     # Sort by score descending
#     recommendations.sort(key=lambda x: x[1], reverse=True)

#     # Return only jobs (not scores)
#     return [job for job, score in recommendations if score > 0]

def recommend_jobs(student, jobs):
    recommended = []

    student_skills = student.skills.lower().split(",")

    for job in jobs:
        job_skills = job.required_skills.lower().split(",")

        match_count = 0
        for skill in student_skills:
            if skill.strip() in job_skills:
                match_count += 1

        if match_count >= 1:
            recommended.append(job)

    return recommended
