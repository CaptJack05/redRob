"""
data.py
=======
Resume and Job Description datasets for the Redrob AI Campus Hackathon.

Source: Redrob_Hackathon_Problem_Sheet.pdf -- Pages 4 & 5
"""

# ---------------------------------------------------------------------------
# RESUMES -- 10 Indian university student candidates
# ---------------------------------------------------------------------------
# Each entry has:
#   id       - unique identifier
#   name     - candidate name (for friendly output)
#   skills   - raw comma-separated skill string (as-is from the resume)

RESUMES = [
    {
        "id": "R01",
        "name": "Candidate 1",
        "skills": "Python, SQL, JavaScript, HTML, CSS, React",
    },
    {
        "id": "R02",
        "name": "Candidate 2",
        "skills": "Java, Spring Boot, MySQL, AWS, Docker",
    },
    {
        "id": "R03",
        "name": "Candidate 3",
        "skills": "Python, Django, PostgreSQL, Redis, Kubernetes",
    },
    {
        "id": "R04",
        "name": "Candidate 4",
        "skills": "JavaScript, Node.js, Express, MongoDB, TypeScript",
    },
    {
        "id": "R05",
        "name": "Candidate 5",
        "skills": "C++, Data Structures, Algorithms, SQL, Git",
    },
    {
        "id": "R06",
        "name": "Candidate 6",
        "skills": "Python, Machine Learning, NLP, PyTorch, Scikit-learn",
    },
    {
        "id": "R07",
        "name": "Candidate 7",
        "skills": "Java, Hibernate, Spring, Oracle DB, Jenkins",
    },
    {
        "id": "R08",
        "name": "Candidate 8",
        "skills": "Swift, iOS Development, Firebase, Xcode, Git",
    },
    {
        "id": "R09",
        "name": "Candidate 9",
        "skills": "Go, Microservices, gRPC, Docker, PostgreSQL",
    },
    {
        "id": "R10",
        "name": "Candidate 10",
        "skills": "Kotlin, Android SDK, Jetpack Compose, Retrofit",
    },
]

# ---------------------------------------------------------------------------
# JOB DESCRIPTIONS -- 3 Korean technology companies
# ---------------------------------------------------------------------------
# Each entry has:
#   id           - unique identifier
#   title        - job role title
#   company      - hiring company name
#   requirements - raw comma-separated required skills string
#   description  - plain-text job description blurb

JOB_DESCRIPTIONS = [
    {
        "id": "JD1",
        "title": "Frontend Developer",
        "company": "Kakao (Seoul)",
        "requirements": "JavaScript, React, HTML, CSS, TypeScript, Redux",
        "description": (
            "We are looking for a Frontend Developer who is proficient in "
            "modern JavaScript frameworks, especially React."
        ),
    },
    {
        "id": "JD2",
        "title": "Backend Developer",
        "company": "Naver (Seongnam)",
        "requirements": "Python, Django, PostgreSQL, Docker, Redis, REST API",
        "description": (
            "Join our team as a Backend Developer to build scalable APIs "
            "and manage database systems using Python and Django."
        ),
    },
    {
        "id": "JD3",
        "title": "Data Scientist",
        "company": "Line (Seoul)",
        "requirements": "Python, Machine Learning, Scikit-learn, Pandas, NumPy, SQL",
        "description": (
            "We need a Data Scientist to analyse complex datasets and build "
            "predictive models using machine learning libraries."
        ),
    },
]
