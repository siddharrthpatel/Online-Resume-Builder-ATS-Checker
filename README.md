# 📄 Online Resume Builder & Rule-Based ATS Analyzer (Without AI)
**MCA Mini Project**

A full-fledged, deterministic, AI-free Resume Builder and Applicant Tracking System (ATS) readiness analyzer built with **Python**, **Streamlit**, and **fpdf2**.

---

## 🌟 Project Overview
Most modern commercial ATS platforms (e.g., Taleo, Workday, Greenhouse, Lever) do not rely on non-deterministic generative AI models to score candidates. Instead, they use **deterministic parsing algorithms**, **regular expressions**, **keyword frequency matrices**, and **structural heuristics**.

This project implements an industry-standard, rule-based ATS evaluation engine paired with an intuitive multi-step web application and instant ATS-compliant PDF generation.

---

## 📌 Architecture & Application Flow
The application follows the exact 5-stage architecture pipeline:

```
[ Step 1: Home Page ]
        ↓
[ Step 2: Resume Form ] (Personal, Education, Skills, Projects, Experience, Certifications)
        ↓
[ Step 3: Template Selection ] (Classic, Modern, Fresher)
        ↓
[ Step 4: ATS Readiness Analysis ] (Rule-Based Heuristics, Action Verbs, Metrics, JD Match)
        ↓
[ Step 5: Resume Preview & PDF Download ] (Live HTML Preview & Vector PDF Export)
```

---

## 📁 Project Directory Structure
```
d:/MCA Mini Project/
├── app.py                      # Main application entry point & workflow orchestrator
├── requirements.txt            # Project dependencies (Streamlit & fpdf2)
├── README.md                   # Complete documentation and viva guide
├── assets/
│   └── style.css               # Clean styling for steppers, meters, and cards
└── modules/
    ├── __init__.py             # Python package indicator
    ├── state_manager.py        # Streamlit session state and sample data management
    ├── form_sections.py        # Interactive modular input form tabs
    ├── ats_analyzer.py         # Non-AI ATS scoring, regex validation & heuristics
    ├── templates.py            # Responsive HTML/CSS preview renderers
    └── pdf_generator.py        # ATS-friendly vector PDF generator using fpdf2
```

---

## ⚙️ Module Breakdown & Technical Design

### 1. `modules/ats_analyzer.py` (Core Engine)
- **Zero AI / Zero External API Dependency**: Uses purely algorithmic evaluation.
- **Contact Integrity Check**: Validates RFC-compliant email syntax via regex (`^[\w\.-]+@[\w\.-]+\.\w+$`), phone numbers, and LinkedIn/GitHub links (15 pts).
- **Summary & Readability**: Computes word count distribution (optimal 40–80 words), flags first-person pronouns (`I`, `me`, `my`) to enforce executive tone (15 pts).
- **Technical Skills Density**: Tokenizes and cross-references multi-category technical keywords (20 pts).
- **Power Action Verbs Analysis**: Scans bullet starters against a database of 60+ power verbs (*Spearheaded, Engineered, Optimized, Automated*) (10 pts).
- **Quantifiable Metrics Detector**: Uses regex to identify numbers, percentages, speedups, and dollar metrics (`\b\d+%\b`, `\b\d+k\b`, `\b\d+\+`) (10 pts).
- **Cliché / Buzzword Penalty**: Penalizes overused empty phrases (*team player, hard worker, go-getter*).
- **Job Description Matcher**: Calculates technical token intersection against an uploaded/pasted Job Description to show Keyword Match % and Missing Skills.

### 2. `modules/pdf_generator.py` (Vector PDF Generation)
- Generates clean, single-column, machine-readable PDFs using `fpdf2`.
- Avoids multi-column nested frames and complex tables that cause ATS parsers to misread line sequences.
- Sanitizes UTF-8 strings into ASCII/Latin-1 standard encodings to prevent character corruptions.
- Embeds standard document metadata (Title, Author, Subject) for ATS parser indexing.

### 3. `modules/templates.py` (Visual Renderers)
- **Classic**: Traditional corporate single-column layout with serif typography (Times New Roman), favored by financial and large enterprise recruiters.
- **Modern**: Sleek tech layout with Helvetica typography, colored left-accent border, and categorized skill pills.
- **Fresher**: Tailored specifically for MCA/BCA students—prioritizes Education and Academic Projects before experience.

---

## 🚀 Setup & Execution Guide

### Prerequisites
- Python 3.9 to 3.14 installed on your system.
- Pip package manager.

### Step 1: Open Terminal in Project Directory
```powershell
cd "d:\MCA Mini Project"
```

### Step 2: Install Dependencies
```powershell
pip install -r requirements.txt
```

### Step 3: Launch the Application
```powershell
streamlit run app.py
```

The application will launch in your default web browser at `http://localhost:8501`.

---

## 🎓 Viva-Voce Questions & Answers (For Project Evaluators)

### Q1: Why did you build this project "Without AI"?
**Answer:**
> While LLM-based tools exist, they are non-deterministic (produce different outputs for the same input), introduce recurring API costs/latency, and can hallucinate. In contrast, real-world Applicant Tracking Systems (ATS) like Taleo and Workday use deterministic parsing algorithms, regular expressions, and keyword matrices. Our rule-based implementation simulates real ATS parsers accurately, is 100% free, runs completely offline, and provides predictable, transparent scoring criteria.

### Q2: What criteria does your ATS Scoring Algorithm use?
**Answer:**
> The engine scores out of 100 points across 6 weighted categories:
> 1. Contact & Identity (15%) - Full name, email regex, phone, LinkedIn/GitHub links.
> 2. Summary & Profile (15%) - Word count sweet spot (30-90 words), absence of informal first-person pronouns.
> 3. Education Completeness (15%) - Degree, institution, year, score/CGPA.
> 4. Technical Skill Density (20%) - Categorized technical tokens.
> 5. Impact & Metrics (25%) - Strong action verbs starting bullets, quantifiable impact (%, numbers).
> 6. Formatting & Cliché Checks (10%) - Penalty for unprovable buzzwords.

### Q3: Why is single-column layout preferred for ATS resumes?
**Answer:**
> Many ATS parsers read document streams top-to-bottom, left-to-right. In multi-column or table-heavy templates, parsers often read horizontally across columns, conflating text from Column A with Column B and garbling skills, work history, and contact details. Single-column layouts guarantee 100% linear text extraction accuracy.

### Q4: How does the PDF generation avoid character encoding issues?
**Answer:**
> The `sanitize_text` function intercepts non-standard Unicode characters (such as smart quotes `“ ”`, em-dashes `—`, and bullet points `•`) and converts them into standard ASCII equivalents before passing them to the PDF vector canvas. This ensures zero runtime crashes and renders clean, selectable text.

---

## 👥 Contributors & Academic Info
- **Degree**: Master of Computer Applications (MCA)
- **Project Type**: MCA Mini Project
- **Tech Stack**: Python, Streamlit, fpdf2, HTML5/CSS3
