from parser import extract_text
from skills import find_skills
from ats import calculate_score


def rank_resumes(uploaded_files):
    """
    Rank resumes based on ATS score.
    Returns a list sorted in descending order.
    """

    rankings = []

    for file in uploaded_files:

        try:
            # Extract text
            text = extract_text(file)

            # Find skills
            skills = find_skills(text)

            # Calculate ATS score
            score = calculate_score(skills)

            rankings.append({
                "filename": file.name,
                "score": score,
                "skills": skills,
                "text": text
            })

        except Exception as e:

            rankings.append({
                "filename": file.name,
                "score": 0,
                "skills": [],
                "text": "",
                "error": str(e)
            })

    rankings.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return rankings