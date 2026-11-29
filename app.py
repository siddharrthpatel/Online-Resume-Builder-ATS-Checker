# app.py - Online Resume Builder & ATS Checker
# MCA Mini Project (Python + Streamlit + FPDF)

import streamlit as st
import os

from modules.state_manager import (
    init_state,
    load_sample,
    reset_resume,
    calculate_completeness
)
from modules.form_sections import render_form
from modules.ats_analyzer import analyze_resume, ACTION_VERBS
from modules.templates import render_preview
from modules.pdf_generator import generate_pdf

# Page configuration
st.set_page_config(
    page_title="Online Resume Builder",
    page_icon="📄",
    layout="wide"
)

# Initialize session state variables
init_state()

# Optional minimal custom styling
css_path = os.path.join(os.path.dirname(__file__), "assets", "style.css")
if os.path.exists(css_path):
    with open(css_path, "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# SIDEBAR NAVIGATION & CONTROLS

st.sidebar.title("📄 Resume Builder")
st.sidebar.caption("MCA Mini Project • ATS-Friendly (Without AI)")

menu = st.sidebar.radio(
    "Go to",
    ["Home", "Resume Builder", "ATS Score Checker", "Tips & Guide"],
    index=0
)

st.sidebar.markdown("---")

# Completeness meter
completeness = calculate_completeness(st.session_state.resume)
st.sidebar.write(f"**Resume Completeness: {completeness}%**")
st.sidebar.progress(completeness / 100.0)

st.sidebar.markdown("---")
st.sidebar.subheader("Quick Actions")

col_btn1, col_btn2 = st.sidebar.columns(2)
with col_btn1:
    if st.button("Load Demo", use_container_width=True):
        load_sample()
        st.rerun()

with col_btn2:
    if st.button("Clear All", use_container_width=True):
        reset_resume()
        st.rerun()

# 1. HOME PAGE

if menu == "Home":
    st.title("📄 Online Resume Builder & ATS Checker")
    st.write(
        "A simple, privacy-friendly online resume builder designed to create "
        "**ATS-friendly (Applicant Tracking System)** single-column resumes with zero AI dependency."
    )

    st.markdown("---")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.subheader("1. Simple Form")
        st.write("Fill in your personal info, education, skills, experience, and projects in clear sections.")
    with col2:
        st.subheader("2. ATS-Safe PDF")
        st.write("Generates single-column vector PDFs that ATS parsers can read accurately without scrambling.")
    with col3:
        st.subheader("3. Rule-Based Scoring")
        st.write("Check your resume against ATS rules: action verbs, measurable metrics, and job keyword match.")

    st.markdown("---")

    st.info("💡 **Getting Started:** Click on **'Load Demo'** in the left sidebar to see a filled sample resume, or select **'Resume Builder'** to create your own.")


# 2. RESUME BUILDER (Form + Live Preview Side-by-Side)

elif menu == "Resume Builder":
    st.title("🛠️ Resume Builder")
    st.caption("Enter your details in the tabs below. Preview and download your resume on the right.")

    mode = st.radio(
        "View Layout",
        ["Side-by-Side", "Full Width Form", "Preview Only"],
        horizontal=True,
        label_visibility="collapsed"
    )

    if mode == "Side-by-Side":
        col_form, col_preview = st.columns([1.3, 0.85], gap="medium")

        with col_form:
            render_form()

        with col_preview:
            st.subheader("Live Preview & PDF")

            c1, c2 = st.columns([1, 1])
            with c1:
                template_options = ["Classic", "Modern-minimal", "Compact"]
                current_template = st.session_state.resume.get("template", "Classic")
                if current_template not in template_options:
                    current_template = "Classic"
                
                selected_template = st.selectbox(
                    "Choose Template",
                    template_options,
                    index=template_options.index(current_template)
                )
                st.session_state.resume["template"] = selected_template

            with c2:
                st.write("")
                st.write("")
                try:
                    pdf_bytes = generate_pdf(st.session_state.resume, template_name=selected_template)
                    file_name = st.session_state.resume.get("personal", {}).get("name", "Resume").replace(" ", "_")
                    st.download_button(
                        label="📥 Download PDF",
                        data=pdf_bytes,
                        file_name=f"{file_name}_{selected_template}.pdf",
                        mime="application/pdf",
                        type="primary",
                        use_container_width=True
                    )
                except Exception as e:
                    st.error(f"Error creating PDF: {e}")

            preview_html = render_preview(st.session_state.resume, template_name=selected_template)
            st.components.v1.html(preview_html, height=850, scrolling=True)

    elif mode == "Full Width Form":
        render_form()

    else: # Preview Only
        st.subheader("Live Preview & PDF")
        c1, c2 = st.columns([1, 1])
        with c1:
            template_options = ["Classic", "Modern-minimal", "Compact"]
            current_template = st.session_state.resume.get("template", "Classic")
            if current_template not in template_options:
                current_template = "Classic"
            
            selected_template = st.selectbox(
                "Choose Template",
                template_options,
                index=template_options.index(current_template)
            )
            st.session_state.resume["template"] = selected_template

        with c2:
            st.write("")
            st.write("")
            try:
                pdf_bytes = generate_pdf(st.session_state.resume, template_name=selected_template)
                file_name = st.session_state.resume.get("personal", {}).get("name", "Resume").replace(" ", "_")
                st.download_button(
                    label="📥 Download PDF",
                    data=pdf_bytes,
                    file_name=f"{file_name}_{selected_template}.pdf",
                    mime="application/pdf",
                    type="primary",
                    use_container_width=True
                )
            except Exception as e:
                st.error(f"Error creating PDF: {e}")

        preview_html = render_preview(st.session_state.resume, template_name=selected_template)
        st.components.v1.html(preview_html, height=850, scrolling=True)

# 3. ATS SCORE CHECKER

elif menu == "ATS Score Checker":
    st.title("🎯 ATS Readiness & Keyword Checker")
    st.write("Evaluates your resume using deterministic ATS parsing rules (action verbs, quantifiable metrics, and job keywords).")

    st.subheader("Optional: Paste Target Job Description")
    st.session_state.target_jd = st.text_area(
        "Paste job description here to check keyword match percentage:",
        value=st.session_state.target_jd,
        height=120,
        placeholder="e.g. Looking for a Python Developer with knowledge of Django, PostgreSQL, Git and REST APIs..."
    )

    results = analyze_resume(st.session_state.resume, target_jd=st.session_state.target_jd)

    st.markdown("---")
    
    # Score Card
    c_score, c_detail = st.columns([1, 2])
    with c_score:
        st.metric("Overall ATS Score", f"{results['score']} / 100", results['grade'])
        st.caption(f"Status: **{results['grade']}**")

    with c_detail:
        st.write("### Evaluation Checklist")
        st.write(f"- Resume Completeness: **{completeness}%**")
        st.write(f"- Action Verbs Detected: **{len(results['action_verbs'])}** ({', '.join(results['action_verbs'][:5]) if results['action_verbs'] else 'None'})")
        st.write(f"- Quantifiable Metrics: **{len(results['metrics'])}** ({', '.join(results['metrics'][:3]) if results['metrics'] else 'None'})")

    # Job Description Match result
    if results.get("jd_result"):
        st.markdown("---")
        st.subheader("Job Description Keyword Match")
        jd = results["jd_result"]
        st.write(f"**Match Rate:** {jd['match_pct']}%")
        
        c_m1, c_m2 = st.columns(2)
        with c_m1:
            st.success("**Matched Keywords in Resume:**")
            st.write(", ".join(jd["matched"]) if jd["matched"] else "None")
        with c_m2:
            st.warning("**Missing Keywords from Job Description:**")
            st.write(", ".join(jd["missing"]) if jd["missing"] else "None missing!")

    st.markdown("---")

    # Feedback lists
    c_pass, c_warn = st.columns(2)
    with c_pass:
        st.write("#### ✅ Passed Checks")
        for item in results["feedback"]:
            st.write(f"- {item}")

    with c_warn:
        st.write("#### ⚠️ Suggestions for Improvement")
        if results["warnings"]:
            for item in results["warnings"]:
                st.write(f"- {item}")
        else:
            st.write("All checks passed with no warnings!")

# 4. TIPS & GUIDE

elif menu == "Tips & Guide":
    st.title("📚 ATS Resume Writing Guide")
    st.write("Best practices to ensure your resume passes Applicant Tracking Systems:")

    t1, t2, t3 = st.tabs(["ATS Formatting Rules", "Action Verbs List", "Quantifying Bullet Points"])

    with t1:
        st.markdown("""
        ### Why Formatting Matters for ATS
        1. **Use Single-Column Layouts:** Multi-column templates confuse text extraction software, which reads left-to-right across columns.
        2. **Standard Fonts:** Stick to standard fonts like **Times New Roman** or **Arial/Helvetica** (10-12 pt).
        3. **Standard Headings:** Use standard titles like *Education*, *Skills*, *Work Experience*, and *Projects*. Avoid creative names like *My Journey*.
        4. **Real Selectable Text:** Never use an image or scanned copy as a resume. The text must be selectable.
        5. **No Tables or Graphics:** Charts, progress bars, and photos cannot be parsed by ATS engines.
        """)

    with t2:
        st.markdown("""
        ### Strong Action Verbs for Tech Resumes
        Always start your bullet points with an active verb:
        * **Development:** Developed, Built, Implemented, Engineered, Designed, Integrated, Automated.
        * **Optimization:** Optimized, Refactored, Streamlined, Reduced, Accelerated.
        * **Collaboration:** Collaborated, Spearheaded, Maintained, Deployed, Mentored.
        """)

    with t3:
        st.markdown("""
        ### Examples of Quantifying Achievements
        * ❌ *Worked on backend APIs using Python.*
        * ✅ *Developed 10+ RESTful APIs using Python & FastAPI serving 50k+ daily requests.*
        * ❌ *Improved database performance.*
        * ✅ *Optimized SQL queries in PostgreSQL, reducing API response times by 30%.*
        * ❌ *Made reports automated.*
        * ✅ *Automated daily reporting scripts in Python, saving 5 hours of manual work weekly.*
        """)
