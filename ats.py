from skills import skills_list

def calculate_score(skills):

    total_skills = len(skills_list)

    score = (len(skills) / total_skills) * 100

    return min(round(score), 100)