from utils.docx_reader import extract_docx_text
from utils.pdf_reader import extract_pdf_text
from utils.text_cleaner import clean_text
from utils.skill_extractor import extract_skills
from utils.scorer import calculate_score

import streamlit as st

# Configure the page
st.set_page_config(
    page_title="TalentMatch AI",
    page_icon="🤖",
    layout="wide"
)

# Sidebar
with st.sidebar:
    st.header("About")

    st.write("""
Welcome to **TalentMatch AI**.

This application helps recruiters:

- Upload resumes
- Analyze candidate skills
- Match resumes with job descriptions
- Score candidates
- Rank applicants
""")

    st.divider()

    st.caption("InternGrow AI Internship - Task 1")

    st.divider()

    #Search candidate by skill
    search_skill = st.text_input(
        "Search Candidate Skill"
    )

    st.divider()

    #Minimum ATS score
    minimum_score = st.slider(
        "Minimum ATS Score",
        min_value=0,
        max_value=100,
        value=50
    )

# Main Title
st.title("TalentMatch AI")

st.subheader("Intelligent Resume Screening System")

st.caption("Helping recruiters find the best candidates in seconds.")

st.divider()

# Description
st.info("""
Welcome to TalentMatch AI.

Upload a candidate's resume and paste the job description.

Our AI will:

- Extract resume text

- Identify candidate skills

- Compare skills with the job description

- Generate a compatibility score

- Rank candidates
""")

# Resume Upload
skills = []
resume_text = ""

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx"]
)

# Process uploaded resume
if uploaded_file:

    st.success("Resume Uploaded Successfully!")

    st.write(f"**File Name:** {uploaded_file.name}")
    st.write(f"**File Size:** {uploaded_file.size / 1024:.2f} KB")
    st.write(f"**File Type:** {uploaded_file.type}")

    try:

        if uploaded_file.type == "application/pdf":
            resume_text = extract_pdf_text(uploaded_file)

        elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
            resume_text = extract_docx_text(uploaded_file)

        resume_text = clean_text(resume_text)

        # Extract skills
        skills = extract_skills(resume_text)

        if search_skill:
            skill_in_list = search_skill.lower() in [
                skill.lower() for skill in skills
            ]
            skill_in_raw_text = search_skill.lower() in resume_text.lower()

            if skill_in_list or skill_in_raw_text:
                st.success(
                    f"Candidate has the skill: {search_skill}"
                )
            else:
                st.warning(
                    f"This candidate does not have the skill: {search_skill}"
                )

        # Display extracted text
        st.subheader("Extracted Resume Text")

        st.text_area(
            "Resume Content",
            resume_text,
            height=300
        )

        # Display skills
        st.subheader("Skills Identified")

        if skills:
            for skill in skills:
                st.success(skill)
        else:
            st.warning("No matching skills found.")

    except Exception as e:
        st.error(f"Error reading file: {e}")

# Job Description
job_description = st.text_area(
    "Job Description",
    placeholder="Paste the job description here..."
)

# Analyze Button
analyze = st.button(
    "Analyze Resume",
    disabled=(
        uploaded_file is None
        or job_description.strip() == ""
    )
)

if analyze:
    job_skills = extract_skills(job_description)

    st.subheader("Job Skills")

    if job_skills:
        for skill in job_skills:
            st.success(skill)
    else:
        st.warning(
            "No recognizable skills found in the job description."
        )
    # Compare skills
    matched_skills = []
    missing_skills = []

    for skill in job_skills:
        if skill in skills:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)
    # Calculate score
    score = calculate_score(
        matched_skills,
        len(job_skills)
    )
    below_minimum = score < minimum_score

    if below_minimum:
        st.warning(
            f"Candidate scored {score}%. "
            f"Minimum required score is {minimum_score}%. "
            f"Showing full analysis below anyway."
        )
    # Matched and missing skills
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Matched Skills")

        if matched_skills:
            for skill in matched_skills:
                st.success(skill)
        else:
            st.warning("No matched skills.")
    with col2:
        st.subheader("Missing Skills")

        if missing_skills:
            for skill in missing_skills:
                st.error(skill)
        else:
            st.success(
                "Candidate has all required skills!"
            )

    st.divider()
    # Match Summary
    st.subheader("Match Summary")

    st.write(
        f"Matched Skills: {len(matched_skills)}"
    )

    st.write(
        f"Missing Skills: {len(missing_skills)}"
    )

    st.write(
        f"Total Required Skills: {len(job_skills)}"
    )
    # ATS Score
    st.subheader("Resume Match Score")

    st.progress(score / 100)

    st.metric(
        "ATS Match Score",
        f"{score}%"
    )
    # Candidate Status
    st.subheader("Candidate Status")

    if score >= 80:
        status = "Shortlisted"
    elif score >= 60:
        status = "Review"
    else:
        status = "Rejected"

    st.success(status)
    # AI Confidence
    st.subheader("AI Confidence")

    st.caption(
        "Note: this is a simple heuristic estimate (score + 10), "
        "not output from a trained confidence model."
    )

    confidence = min(100, score + 10)

    st.progress(confidence / 100)

    st.metric(
        "Confidence",
        f"{confidence}%"
    )

    st.divider()

    # Only celebrate when the candidate actually cleared the bar
    if not below_minimum:
        st.subheader("Analysis Completed")
        st.success(
            "Resume analysis completed successfully!"
        )
    else:
        st.subheader("Analysis Completed")
        st.info(
            "Resume analysis completed. Candidate is below your minimum threshold."
        )