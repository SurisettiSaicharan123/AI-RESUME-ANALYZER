skills_list=[
    "python",
    "java",
    "sql",
    "machine learning",
    "deep learning",
    "tensorflow",
    "pandas",
    "numpy",
    "streamlit"
]

def find_skills(text):
    found_skills=[]

    text=text.lower()

    for skill in skills_list:
        if skill in text:
            found_skills.append(skill)
    return found_skills    


