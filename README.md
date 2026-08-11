# TalentMatch AI

An AI-assisted Resume Screening System built with **Python** and **Streamlit** that helps recruiters quickly analyze resumes, extract candidate skills, compare them with job descriptions, and generate an ATS (Applicant Tracking System) match score.

---

## Project Overview

TalentMatch AI automates the initial resume screening process by:

- Extracting text from PDF and DOCX resumes
- Cleaning and processing resume text
- Identifying candidate skills via keyword matching
- Extracting required skills from a job description
- Comparing candidate skills with job requirements
- Calculating an ATS match score
- Displaying candidate suitability with a simple, interactive dashboard

---

## Features

### 📄 Resume Processing
- Upload PDF resumes
- Upload DOCX resumes
- Extract resume text automatically
- Clean extracted text

### Skill Matching
- Identify technical skills from resumes using a curated keyword list
- Extract required skills from job descriptions the same way
- Fallback substring search so skills outside the fixed list can still be found

### ATS Matching
- Compare resume skills with job requirements
- Show matched skills
- Show missing skills
- Calculate ATS match percentage

### Candidate Analysis
- ATS Match Score with progress bar
- Confidence estimate (heuristic, not a trained model — see note in-app)
- Candidate Status
  - Shortlisted (80%+)
  - Review (60–79%)
  - Rejected (below 60%)

### Search Feature
- Search a single resume for a specific skill via the sidebar

### Minimum ATS Score Filter
- Recruiter-adjustable slider (0–100%)
- Below-threshold candidates are flagged but still fully shown

### User Experience
- Interactive Streamlit interface
- Resume upload confirmation
- Success/warning messaging throughout
- Analysis completion notification with celebration animation

---

## Known Limitations (planned next steps)

- **Single resume at a time** — no multi-resume upload or candidate ranking yet
- **Keyword-based, not true NLP** — skill matching is a fixed list + substring check, not entity extraction (spaCy could replace this)
- **No OCR** — scanned/image-based resumes without a text layer won't extract
- **No export** — results aren't currently downloadable as CSV/PDF

---

## Project Structure

```
TalentMatch-AI/
│
├── app.py
├── requirements.txt
├── README.md
│
├── utils/
│   ├── pdf_reader.py
│   ├── docx_reader.py
│   ├── text_cleaner.py
│   ├── skill_extractor.py
│   └── scorer.py
│
└── sample_resumes/
```

---

# Technologies Used

- Python
- Streamlit
- PDFPlumber
- python-docx
- spaCy
- scikit-learn

---

# Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/InternGrow_TalentMatchAI.git
```

Move into the project directory

```bash
cd InternGrow_TalentMatchAI
```

Create a virtual environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Run the Project

```bash
streamlit run app.py
```

The application will automatically open in your browser.

---

# How to Use

1. Launch the application.
2. Upload a PDF or DOCX resume.
3. Paste the job description.
4. Click **Analyze Resume**.
5. View:
   - Extracted resume text
   - Candidate skills
   - Job skills
   - Matched skills
   - Missing skills
   - ATS Match Score
   - Confidence Estimate
   - Candidate Status

---

# ATS Scoring

The ATS score is calculated using the formula:

```
ATS Score = (Matched Skills / Total Job Skills) × 100
```

Example:

- Job Skills = 10
- Matched Skills = 8

ATS Score = 80%

---

# Screenshots

Add screenshots of:

- Home Page
![Home Page](screenshots/HomePage.png)
- Resume Upload
![Resume Uploaded](screenshots/ResumeUploaded.png)
- Skills Identified
![Skill Identified](screenshots/SkillIdentified.png)
- ATS Match Score And Candidate Status
![ATS Match Score and Candidate Status](screenshots/ATSMatch.png)
- Final Analysis
![Final Analysis](screenshots/FinalAnalysis.png)
---

# Future Improvements

- Rank multiple resumes
- AI-generated resume feedback
- Keyword suggestions
- Resume database
- Export analysis as PDF
- Dashboard analytics
- Recruiter login system
- Candidate history tracking

---

# Author

**Rehab Faisal Imran**

BS Computer Science  
COMSATS University Islamabad, Lahore Campus

---

# Internship

Developed as part of the **InternGrow AI Internship Program**.

---

# License

This project is developed for educational and internship purposes.