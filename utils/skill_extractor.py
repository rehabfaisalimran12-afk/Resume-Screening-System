def extract_skills(text):
    """
    Extract technical skills from resume text.
    """

    skills = [
        "python",
        "java",
        "c++",
        "sql",
        "mysql",
        "postgresql",
        "mongodb",
        "html",
        "css",
        "javascript",
        "react",
        "node.js",
        "flask",
        "fastapi",
        "django",
        "docker",
        "git",
        "github",
        "linux",
        "aws",
        "azure",
        "machine learning",
        "deep learning",
        "tensorflow",
        "pytorch",
        "pandas",
        "numpy",
        "opencv"
    ]

    text = text.lower()

    found_skills = []

    for skill in skills:
        if skill.lower() in text:
            found_skills.append(skill.title())

    return found_skills