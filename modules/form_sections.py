# form_sections.py - Clean input form sections for resume builder

import streamlit as st
import re

def render_form():
    """Renders the tabs and input fields for resume content"""
    resume = st.session_state.resume

    tabs = st.tabs([
        "Personal",
        "Education",
        "Skills",
        "Experience",
        "Projects",
        "Certifications",
        "Optional"
    ])

    # 1. Personal Details
    with tabs[0]:
        st.subheader("Personal & Contact Details")
        
        c1, c2 = st.columns(2)
        with c1:
            resume["personal"]["name"] = st.text_input("Full Name *", value=resume["personal"].get("name", ""))
            resume["personal"]["email"] = st.text_input("Email Address *", value=resume["personal"].get("email", ""))
            resume["personal"]["location"] = st.text_input("City, State", value=resume["personal"].get("location", ""))
            resume["personal"]["github"] = st.text_input("GitHub URL", value=resume["personal"].get("github", ""))

        with c2:
            resume["personal"]["title"] = st.text_input("Target Job Title *", value=resume["personal"].get("title", ""))
            resume["personal"]["phone"] = st.text_input("Phone Number *", value=resume["personal"].get("phone", ""))
            resume["personal"]["linkedin"] = st.text_input("LinkedIn URL", value=resume["personal"].get("linkedin", ""))
            resume["personal"]["portfolio"] = st.text_input("Portfolio / Website", value=resume["personal"].get("portfolio", ""))

        summary = st.text_area(
            "Professional Summary / Career Objective",
            value=resume["personal"].get("summary", ""),
            height=100,
            help="Keep it 2-3 lines (40 to 80 words) summarizing your background and key skills."
        )
        resume["personal"]["summary"] = summary

        # Word count helper
        word_count = len(summary.split()) if summary.strip() else 0
        if 30 <= word_count <= 85:
            st.caption(f":green[Length: {word_count} words (Optimal)]")
        elif word_count > 85:
            st.caption(f":orange[Length: {word_count} words (A bit long for ATS, try to keep under 80 words)]")
        elif word_count > 0:
            st.caption(f":blue[Length: {word_count} words (Aim for 40-75 words)]")

    # 2. Education
    with tabs[1]:
        st.subheader("Education Background")
        edus = resume.get("education", [])

        if st.button("+ Add Education", key="btn_add_edu"):
            edus.append({"degree": "", "college": "", "location": "", "year": "", "score": ""})
            st.rerun()

        for i, edu in enumerate(edus):
            with st.expander(f"Degree #{i+1}: {edu.get('degree') or 'New Entry'}", expanded=(i == 0)):
                col1, col2 = st.columns(2)
                with col1:
                    edu["degree"] = st.text_input(f"Degree / Program", value=edu.get("degree", ""), key=f"deg_{i}")
                    edu["college"] = st.text_input(f"College / University", value=edu.get("college", ""), key=f"coll_{i}")
                    edu["location"] = st.text_input(f"Location (City)", value=edu.get("location", ""), key=f"eloc_{i}")
                with col2:
                    edu["year"] = st.text_input(f"Duration / Year (e.g. 2023 - 2025)", value=edu.get("year", ""), key=f"eyear_{i}")
                    edu["score"] = st.text_input(f"Score / CGPA / %", value=edu.get("score", ""), key=f"escore_{i}")

                if len(edus) > 1:
                    if st.button(f"Remove Entry #{i+1}", key=f"del_edu_{i}"):
                        edus.pop(i)
                        st.rerun()

    # 3. Skills
    with tabs[2]:
        st.subheader("Technical & Soft Skills")
        st.caption("Group skills into standard categories separated by commas:")
        skills = resume.get("skills", {})

        skills["languages"] = st.text_input(
            "Programming Languages",
            value=skills.get("languages", ""),
            placeholder="e.g. Python, Java, C++, JavaScript, SQL"
        )
        skills["frameworks"] = st.text_input(
            "Frameworks & Libraries",
            value=skills.get("frameworks", ""),
            placeholder="e.g. Django, FastAPI, React, Streamlit, Spring Boot"
        )
        skills["tools"] = st.text_input(
            "Tools & Databases",
            value=skills.get("tools", ""),
            placeholder="e.g. Git, Docker, PostgreSQL, MySQL, VS Code, Postman"
        )
        skills["soft_skills"] = st.text_input(
            "Soft Skills",
            value=skills.get("soft_skills", ""),
            placeholder="e.g. Problem Solving, Team Collaboration, Communication"
        )

    # 4. Experience / Internships
    with tabs[3]:
        st.subheader("Work Experience & Internships")
        exps = resume.get("experience", [])

        if st.button("+ Add Experience", key="btn_add_exp"):
            exps.append({"role": "", "company": "", "location": "", "duration": "", "details": ""})
            st.rerun()

        for i, exp in enumerate(exps):
            with st.expander(f"Position #{i+1}: {exp.get('role') or 'New Position'}", expanded=(i == 0)):
                col1, col2 = st.columns(2)
                with col1:
                    exp["role"] = st.text_input("Job Title / Role", value=exp.get("role", ""), key=f"erole_{i}")
                    exp["company"] = st.text_input("Company Name", value=exp.get("company", ""), key=f"ecomp_{i}")
                with col2:
                    exp["location"] = st.text_input("Location", value=exp.get("location", ""), key=f"exploc_{i}")
                    exp["duration"] = st.text_input("Duration (e.g. Jun 2024 - Present)", value=exp.get("duration", ""), key=f"edur_{i}")

                exp["details"] = st.text_area(
                    "Bullet Points (One achievement per line)",
                    value=exp.get("details", ""),
                    height=90,
                    help="Start each line with an action verb (e.g., Developed, Built, Automated) and include numbers if possible.",
                    key=f"edet_{i}"
                )

                if len(exps) > 1:
                    if st.button(f"Remove Position #{i+1}", key=f"del_exp_{i}"):
                        exps.pop(i)
                        st.rerun()

    # 5. Projects
    with tabs[4]:
        st.subheader("Academic & Personal Projects")
        projs = resume.get("projects", [])

        if st.button("+ Add Project", key="btn_add_proj"):
            projs.append({"title": "", "tech_stack": "", "link": "", "details": ""})
            st.rerun()

        for i, pr in enumerate(projs):
            with st.expander(f"Project #{i+1}: {pr.get('title') or 'New Project'}", expanded=(i == 0)):
                col1, col2 = st.columns(2)
                with col1:
                    pr["title"] = st.text_input("Project Title", value=pr.get("title", ""), key=f"ptitle_{i}")
                    pr["tech_stack"] = st.text_input("Technologies Used", value=pr.get("tech_stack", ""), placeholder="e.g. Python, Streamlit, FPDF", key=f"ptech_{i}")
                with col2:
                    pr["link"] = st.text_input("Project Link / GitHub Repo", value=pr.get("link", ""), key=f"plink_{i}")

                pr["details"] = st.text_area(
                    "Description Points (One per line)",
                    value=pr.get("details", ""),
                    height=80,
                    key=f"pdet_{i}"
                )

                if len(projs) > 1:
                    if st.button(f"Remove Project #{i+1}", key=f"del_proj_{i}"):
                        projs.pop(i)
                        st.rerun()

    # 6. Certifications & Achievements
    with tabs[5]:
        st.subheader("Certifications & Key Achievements")
        
        c_text = "\n".join(resume.get("certifications", []))
        certs_input = st.text_area("Certifications (One per line)", value=c_text, height=90)
        resume["certifications"] = [c.strip() for c in certs_input.split("\n") if c.strip()]

        a_text = "\n".join(resume.get("achievements", []))
        ach_input = st.text_area("Achievements / Honors (One per line)", value=a_text, height=90)
        resume["achievements"] = [a.strip() for a in ach_input.split("\n") if a.strip()]

    # 7. Optional Details
    with tabs[6]:
        st.subheader("Additional Optional Sections")
        opt = resume.get("optional", {})

        opt["languages_known"] = st.text_input(
            "Languages Known",
            value=opt.get("languages_known", ""),
            placeholder="e.g. English, Hindi, Kannada"
        )
        opt["extracurricular"] = st.text_area(
            "Extracurricular Activities",
            value=opt.get("extracurricular", ""),
            height=70,
            placeholder="e.g. Core member of college coding club, participated in tech symposiums"
        )
        opt["publications"] = st.text_area(
            "Publications (if any)",
            value=opt.get("publications", ""),
            height=60,
            placeholder="e.g. Paper published in college journal"
        )
