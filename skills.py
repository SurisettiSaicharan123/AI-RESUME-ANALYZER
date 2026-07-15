skills_list=[
    "python",
    "java",
    "c",
    "c++",
    "javascript",
    "typescript",
    "html",
    "css",
    "react",
    "angular",
    "vue",
    "node.js",
    "express",
    "fastapi",
    "flask",
    "django",

    "sql",
    "mysql",
    "postgresql",
    "mongodb",
    "sqlite",

    "git",
    "github",

    "docker",
    "kubernetes",

    "aws",
    "azure",
    "gcp",

    "machine learning",
    "deep learning",
    "tensorflow",
    "keras",
    "pytorch",

    "numpy",
    "pandas",
    "scikit-learn",

    "streamlit",
    "linux",
    "rest api",
    "api",
    "oop",
    "data structures",
    "algorithms"
]

def find_skills(text):

    text = text.lower()

    found = []

    for skill in skills_list:
        if skill in text:
            found.append(skill)

    return list(set(found))    


