# state_manager.py - Manages session state and sample data for the Resume Builder

import streamlit as st

def get_sample_resume():
    """Returns sample resume details for testing"""
    return {
        "personal": {
            "name": "Alex Morgan",
            "title": "Software Developer",
            "email": "alex.morgan@email.com",
            "phone": "9876543210",
            "location": "Bengaluru, Karnataka",
            "linkedin": "linkedin.com/in/alexmorgan-dev",
            "github": "github.com/alexmorgan",
            "portfolio": "alexmorgan.dev",
            "summary": "Motivated MCA graduate with practical experience in Python web development and databases. Built REST APIs using Django and FastAPI with 99% uptime. Looking for an entry-level Software Engineer role to contribute to scalable web applications."
        },
        "education": [
            {
                "degree": "Master of Computer Applications (MCA)",
                "college": "National Institute of Technology",
                "location": "Bengaluru",
                "year": "2023 - 2025",
                "score": "8.8 CGPA"
            },
            {
                "degree": "Bachelor of Computer Applications (BCA)",
                "college": "Bangalore University",
                "location": "Bengaluru",
                "year": "2020 - 2023",
                "score": "85%"
            }
        ],
        "skills": {
            "languages": "Python, Java, C++, JavaScript, SQL",
            "frameworks": "Django, FastAPI, React, Streamlit, Flask",
            "tools": "Git, GitHub, Docker, PostgreSQL, MySQL, VS Code",
            "soft_skills": "Problem Solving, Team Work, Communication, Quick Learner"
        },
        "experience": [
            {
                "role": "Python Developer Intern",
                "company": "TechNova Solutions",
                "location": "Bengaluru",
                "duration": "Jun 2024 - Present",
                "details": "Developed REST APIs in Python using FastAPI handling 50k daily requests.\nOptimized SQL queries in PostgreSQL, improving response time by 30%.\nWorked with senior developers in Git code reviews and daily agile standups."
            }
        ],
        "projects": [
            {
                "title": "Online Resume Builder System",
                "tech_stack": "Python, Streamlit, FPDF",
                "link": "github.com/alexmorgan/resume-builder",
                "details": "Developed an ATS-friendly resume builder that generates single-column PDF resumes.\nImplemented rule-based keyword matching algorithm to calculate ATS readiness score.\nAdded live preview and customizable templates for freshers."
            },
            {
                "title": "E-Commerce Web Application",
                "tech_stack": "Django, SQLite, HTML/CSS, Bootstrap",
                "link": "github.com/alexmorgan/ecommerce-app",
                "details": "Built a full-stack shopping portal with user authentication and shopping cart.\nImplemented product search and filter feature reducing search time for 100+ items."
            }
        ],
        "certifications": [
            "Python for Data Science - Coursera (2024)",
            "AWS Certified Cloud Practitioner (2024)"
        ],
        "achievements": [
            "Won 1st prize in Inter-College Coding Contest (2024)",
            "Solved 300+ problems on LeetCode and HackerRank"
        ],
        "optional": {
            "languages_known": "English (Fluent), Hindi (Native)",
            "extracurricular": "Member of College Tech Club, organized Python workshop for juniors",
            "publications": ""
        },
        "template": "Classic"
    }

def get_blank_resume():
    """Returns an empty resume structure"""
    return {
        "personal": {
            "name": "",
            "title": "",
            "email": "",
            "phone": "",
            "location": "",
            "linkedin": "",
            "github": "",
            "portfolio": "",
            "summary": ""
        },
        "education": [
            {"degree": "", "college": "", "location": "", "year": "", "score": ""}
        ],
        "skills": {
            "languages": "",
            "frameworks": "",
            "tools": "",
            "soft_skills": ""
        },
        "experience": [
            {"role": "", "company": "", "location": "", "duration": "", "details": ""}
        ],
        "projects": [
            {"title": "", "tech_stack": "", "link": "", "details": ""}
        ],
        "certifications": [""],
        "achievements": [""],
        "optional": {
            "languages_known": "",
            "extracurricular": "",
            "publications": ""
        },
        "template": "Classic"
    }

def init_state():
    """Initializes Streamlit session state variables"""
    if "resume" not in st.session_state:
        st.session_state.resume = get_blank_resume()
    if "target_jd" not in st.session_state:
        st.session_state.target_jd = ""
    if "form_version" not in st.session_state:
        st.session_state.form_version = 0

def load_sample():
    st.session_state.resume = get_sample_resume()
    st.session_state.form_version = st.session_state.get("form_version", 0) + 1

def reset_resume():
    st.session_state.resume = get_blank_resume()
    st.session_state.form_version = st.session_state.get("form_version", 0) + 1

def calculate_completeness(resume):
    """Calculates how much of the resume is filled in (0 to 100%)"""
    checks = []

    # Check Personal details
    p = resume.get("personal", {})
    checks.append(bool(p.get("name", "").strip()))
    checks.append(bool(p.get("email", "").strip() and p.get("phone", "").strip()))
    checks.append(bool(p.get("summary", "").strip()))

    # Check Education
    edus = resume.get("education", [])
    checks.append(any(e.get("degree", "").strip() and e.get("college", "").strip() for e in edus))

    # Check Skills
    s = resume.get("skills", {})
    checks.append(bool(s.get("languages", "").strip() or s.get("frameworks", "").strip()))

    # Check Projects
    projs = resume.get("projects", [])
    checks.append(any(pr.get("title", "").strip() for pr in projs))

    # Check Experience
    exps = resume.get("experience", [])
    checks.append(any(ex.get("role", "").strip() for ex in exps))

    # Check Certs / Achievements
    certs = resume.get("certifications", [])
    ach = resume.get("achievements", [])
    checks.append(any(c.strip() for c in certs) or any(a.strip() for a in ach))

    completed = sum(1 for c in checks if c)
    total = len(checks)
    percentage = int((completed / total) * 100)
    return percentage
