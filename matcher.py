def calculate_match(resume_skills, job_skills):

    resume_skills = [skill.lower() for skill in resume_skills]
    job_skills = [skill.lower() for skill in job_skills]

    if not job_skills:
        return 0, [], []

    matched = []
    missing = []

    for skill in job_skills:
        if skill in resume_skills:
            matched.append(skill)
        else:
            missing.append(skill)

    percentage = round((len(matched) / len(job_skills)) * 100)

    return percentage, matched, missing