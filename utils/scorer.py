def calculate_score(matched_skills, total_job_skills):
    """
    Calculates the resume match percentage.
    """

    if total_job_skills == 0:
        return 0

    score = (len(matched_skills) / total_job_skills) * 100

    return round(score, 2)