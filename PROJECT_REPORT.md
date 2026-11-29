# 📘 MCA Mini Project Report: Online Resume Builder (ATS-Compliant)

**Project Title:** Online Resume Builder & Rule-Based ATS Readiness Analyzer  
**Course:** Master of Computer Applications (MCA)  
**Technology Stack:** Python 3.x, Streamlit, fpdf2, HTML5/CSS3  
**Architecture Type:** Privacy-First, Zero-Login, Deterministic (Without AI)

---

## 1. Problem Statement and Objectives

### 1.1 Problem Statement
In modern recruitment, over 90% of Fortune 500 companies and leading tech organizations filter incoming job applications using **Applicant Tracking Systems (ATS)** such as Workday, Taleo, Greenhouse, and Lever. 
Candidates often design resumes using graphic-heavy platforms (e.g., Canva or Adobe Photoshop) featuring two-column grids, skill progress bars, icons, images, and text boxes. While visually appealing to human eyes, these resumes are scrambled or completely rejected by ATS text extraction engines.
Furthermore, most existing commercial builders require account creation, place PDF downloads behind paywalls, and use non-deterministic Generative AI models that require recurring API subscriptions and introduce latency.

### 1.2 Objectives
1. **Zero-Login, Privacy-First Architecture:** Allow candidates to build, preview, and download resumes without login credentials or storing personal data on external servers.
2. **True ATS-Compliant PDF Generation:** Generate machine-readable, single-column vector PDFs using standard fonts (Helvetica, Times New Roman) and standard headings.
3. **Live Side-by-Side Preview:** Provide dynamic HTML/CSS rendering beside the form for real-time visual feedback.
4. **Deterministic Rule-Based ATS Checker (Without AI):** Implement an algorithmic scoring model evaluating action verb density, quantifiable metrics, contact completeness, and keyword alignment against job postings.
5. **Data Portability:** Enable JSON import/export for local backup and restore.

---

## 2. Literature Survey & Comparison with Existing Tools

| Evaluation Criteria | **Our Project** | **Canva** | **Zety / Resume.io** |
|:---|:---|:---|:---|
| **ATS Compliant Layout** | ✅ 100% Single-Column | ❌ Often multi-column / graphic-heavy | ⚠️ Partial (Some templates fail ATS) |
| **Selectable Vector Text** | ✅ Yes (Pure text stream) | ⚠️ Often flattens text to raster | ✅ Yes |
| **Login Requirement** | ❌ **No login required** | ⚠️ Required | ⚠️ Required |
| **Pricing / Paywall** | 🆓 **100% Free & Open Source** | ⚠️ Freemium / Paid elements | ❌ High monthly subscription for PDF |
| **Data Privacy** | 🔒 **100% Local / Session-based** | ⚠️ Stored in cloud database | ⚠️ Stored in cloud database |
| **Job Keyword Matcher** | ✅ Built-in (Deterministic) | ❌ None | ⚠️ Behind paid tier |
| **JSON Export/Import** | ✅ Supported | ❌ None | ❌ None |

---

## 3. How ATS Parsing Works & Why Formatting Matters

### 3.1 The ATS Ingestion Pipeline
```
[ PDF / DOCX Document ]
         ↓
[ Text Extraction Layer (OCR / pdftotext) ]
         ↓
[ Section Segmenter (Headings: Education, Experience, Skills) ]
         ↓
[ Entity Recognition & Keyword Matching ]
         ↓
[ Candidate Ranking Score Matrix ]
```

### 3.2 Why Common Design Practices Fail ATS:
1. **Multi-Column & Table Layouts:** Parsers scan left-to-right across lines. A 2-column layout causes lines from column 1 to merge with column 2, creating meaningless sentences (e.g., joining job title with a technical skill).
2. **Icons and Graphical Skill Bars:** Progress bars (e.g. 80% Python) cannot be parsed by text extractors.
3. **Headers/Footers:** Many ATS engines deliberately skip page headers and footers to avoid repeating document titles. Putting contact information in the header often results in candidate rejection.
4. **Non-Standard Section Names:** Headings like "My Life's Journey" instead of "Work Experience" confuse section segmenters.

---

## 4. System Architecture & Data Flow Diagram (DFD)

### 4.1 System Architecture
```
┌───────────────────────────────────────────────────────────────┐
│                    Streamlit Presentation Layer               │
│  [ Home Page ]  [ Builder (Form + Preview) ]  [ ATS Checker ] │
└───────────────────────────────┬───────────────────────────────┘
                                │
                                ▼
┌───────────────────────────────────────────────────────────────┐
│                    Core Business Logic Modules                │
│                                                               │
│   ┌─────────────────────┐         ┌────────────────────────┐  │
│   │   state_manager.py  │ ◄─────► │     form_sections.py   │  │
│   │ (State & JSON I/O)  │         │ (Validation & Inputs)  │  │
│   └──────────┬──────────┘         └────────────────────────┘  │
│              │                                                │
│              ├───────────────────┐                            │
│              ▼                   ▼                            │
│   ┌─────────────────────┐ ┌────────────────────────────────┐  │
│   │   ats_analyzer.py   │ │       pdf_generator.py         │  │
│   │ (Heuristics & Regex)│ │ (fpdf2 Vector Text Generator)  │  │
│   └─────────────────────┘ └────────────────────────────────┘  │
└───────────────────────────────────────────────────────────────┘
```

### 4.2 Data Flow Diagram (DFD Level 1)
1. **User Input:** User enters information in form tabs or uploads a JSON resume.
2. **State Storage:** Data is stored in `st.session_state.resume_data`.
3. **Live Rendering:** `templates.py` renders preview HTML beside the form.
4. **ATS Analysis:** `ats_analyzer.py` tokenizes text, checks regex, and computes scores.
5. **PDF Generation:** `pdf_generator.py` compiles the data into an ATS-friendly PDF.

---

## 5. Use Case & Flowchart

### 5.1 Use Case Specification
* **Actor:** Job Seeker / Student.
* **Preconditions:** Web browser running Python Streamlit application.
* **Main Success Scenario:**
  1. User accesses application home page.
  2. User inputs personal, educational, technical, and professional details.
  3. User views live resume preview rendered beside the form.
  4. User navigates to ATS Checker, pastes job description, and evaluates keyword match rate.
  5. User downloads the ATS-compliant PDF resume with one click.
  6. User exports JSON backup of resume data for future editing.

---

## 6. Test Cases & Verification Results

| Test ID | Test Scenario | Expected Outcome | Actual Result | Status |
|:---|:---|:---|:---|:---|
| **TC-01** | Email Regex Validation | Invalid email (e.g. `user@`) triggers alert | Alert shown: "Please enter valid email" | **PASS** |
| **TC-02** | Character Counter | Live counter displays word & character counts | Accurate count shown in real time | **PASS** |
| **TC-03** | Dynamic Add/Remove | Adds new degree/project and removes cleanly | Lists update without state loss | **PASS** |
| **TC-04** | Action Verb Detection | Bullets starting with "Engineered", "Optimized" detected | Detected in ATS audit list | **PASS** |
| **TC-05** | Metric Detection | Regex detects %, numbers, and scale metrics | Identified in quantifiable metrics list | **PASS** |
| **TC-06** | Vector PDF Selectability | Text in generated PDF can be highlighted and copied | Pure selectable vector text verified | **PASS** |
| **TC-07** | JSON Import/Export | Exported JSON can be re-uploaded to restore fields | Full state restored accurately | **PASS** |

---

## 7. Limitations and Future Scope

### 7.1 Current Limitations
* Supports English language text and standard ASCII/Latin-1 character sets.
* Pure rule-based matching relies on exact stem/token matching without semantic synonym expansion.

### 7.2 Future Scope
1. **Direct LinkedIn Profile Import:** OAuth2 integration to prefill sections from LinkedIn profile.
2. **Multi-Language Support:** Adding UTF-8 Unicode true-type fonts for regional languages.
3. **Cover Letter Generator:** Template-based matched cover letter creator.
4. **Local Offline LLM Option:** Optional integration with local models (e.g. Ollama/Llama-3) for students with GPU workstations.
