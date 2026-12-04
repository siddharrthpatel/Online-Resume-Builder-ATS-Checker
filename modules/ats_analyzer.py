# ats_analyzer.py - Rule-based ATS evaluation logic (Without AI)

import re

# Action verbs commonly looked for in resume bullet points
ACTION_VERBS = [
    "developed", "built", "implemented", "created", "designed", "engineered",
    "optimized", "automated", "configured", "integrated", "maintained", "tested",
    "deployed", "refactored", "analyzed", "spearheaded", "managed", "collaborated",
    "reduced", "increased", "achieved", "improved", "launched", "solved"
]

# Cliché buzzwords that recruiters advise avoiding
CLICHE_WORDS = [
    "hardworking", "hard worker", "team player", "go-getter",
    "punctual", "perfectionist", "dynamic", "self-motivated"
]

# Common tech skills dictionary for JD matching
TECH_WORDS = [
    "python", "java", "c++", "c#", "javascript", "typescript", "php", "sql", "html", "css",
    "django", "flask", "fastapi", "react", "node", "node.js", "angular", "vue", "streamlit",
    "postgresql", "mysql", "mongodb", "redis", "sqlite",
    "git", "github", "docker", "aws", "gcp", "azure", "linux", "rest", "api", "apis"
]

def get_tokens(text):
    """Simple helper to extract lowercase words and tech tokens like C++ or Node.js"""
    return re.findall(r"[a-zA-Z0-9+#]+(?:[./-][a-zA-Z0-9+#]+)*", text.lower())

def analyze_resume(resume, target_jd=""):
    """
    Evaluates resume out of 100 points using straightforward rules.
    """
    score = 0
    feedback = []
    warnings = []

    # 1. Contact & Personal Info (15 Points)
    personal = resume.get("personal", {})
    name = personal.get("name", "").strip()
    email = personal.get("email", "").strip()
    phone = personal.get("phone", "").strip()
    links = personal.get("linkedin", "") + personal.get("github", "") + personal.get("portfolio", "")

    if name:
        score += 4
        feedback.append("Name is included.")
    else:
        warnings.append("Full Name is missing.")

    # Email regex check
    if email and re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email):
        score += 4
        feedback.append("Valid email format found.")
    else:
        warnings.append("Valid email address is missing.")

    # Phone check (at least 10 digits)
    clean_phone = re.sub(r"\D", "", phone)
    if len(clean_phone) >= 10:
        score += 4
        feedback.append("Valid contact number found.")
    else:
        warnings.append("Phone number should be at least 10 digits.")

    if links.strip():
        score += 3
        feedback.append("Profile link (LinkedIn/GitHub/Portfolio) is provided.")
    else:
        warnings.append("Consider adding a LinkedIn or GitHub link.")

    # 2. Professional Summary (15 Points)
    summary = personal.get("summary", "").strip()
    summary_words = len(summary.split()) if summary else 0

    if 30 <= summary_words <= 90:
        score += 10
        feedback.append(f"Summary length is good ({summary_words} words).")
    elif summary_words > 90:
        score += 5
        warnings.append(f"Summary is too long ({summary_words} words). Keep it between 30 and 80 words.")
    elif summary_words > 0:
        score += 5
        warnings.append(f"Summary is short ({summary_words} words). Add more details.")
    else:
        warnings.append("Professional summary or career objective is missing.")

    # Check for informal first-person pronouns
    pronouns = re.findall(r"\b(i|me|my|myself)\b", summary.lower())
    if summary and not pronouns:
        score += 5
        feedback.append("Executive tone: No first-person pronouns ('I', 'my') in summary.")
    elif pronouns:
        warnings.append("Avoid first-person words like 'I' or 'my' in the summary.")

    # 3. Education (15 Points)
    edus = resume.get("education", [])
    valid_edu = [e for e in edus if e.get("degree", "").strip() and e.get("college", "").strip()]
    if len(valid_edu) >= 2:
        score += 15
        feedback.append(f"Added {len(valid_edu)} education qualifications.")
    elif len(valid_edu) == 1:
        score += 12
        feedback.append("Education qualification added.")
    else:
        warnings.append("Education details are missing.")

    # 4. Skills (20 Points)
    skills = resume.get("skills", {})
    all_skills_text = (
        skills.get("languages", "") + " " +
        skills.get("frameworks", "") + " " +
        skills.get("tools", "") + " " +
        skills.get("soft_skills", "")
    )
    skill_words = set(get_tokens(all_skills_text))

    if len(skill_words) >= 10:
        score += 20
        feedback.append(f"Strong skills section with {len(skill_words)} keywords.")
    elif len(skill_words) >= 5:
        score += 14
        feedback.append(f"Moderate skills section ({len(skill_words)} keywords).")
    elif len(skill_words) > 0:
        score += 8
        warnings.append("Add more technical skills and frameworks.")
    else:
        warnings.append("Skills section is empty.")

    # 5. Experience & Projects Impact (25 Points)
    bullets = []
    for exp in resume.get("experience", []):
        for line in exp.get("details", "").split("\n"):
            if line.strip():
                bullets.append(line.strip())

    for proj in resume.get("projects", []):
        for line in proj.get("details", "").split("\n"):
            if line.strip():
                bullets.append(line.strip())

    # Check action verbs
    found_verbs = []
    for b in bullets:
        words = get_tokens(b)
        for w in words[:2]:  # Check first two words of each bullet
            if w in ACTION_VERBS and w not in found_verbs:
                found_verbs.append(w)

    if len(found_verbs) >= 4:
        score += 10
        feedback.append(f"Great use of action verbs: {', '.join(found_verbs[:4])}.")
    elif len(found_verbs) >= 2:
        score += 6
        feedback.append(f"Found {len(found_verbs)} action verbs: {', '.join(found_verbs)}.")
    else:
        warnings.append("Start your bullet points with action verbs (e.g., Developed, Built, Optimized).")

    # Check quantifiable metrics (%, numbers+, 10k, $, users, times)
    all_bullets_text = " ".join(bullets)
    metrics = re.findall(
        r"(?<!\w)(\d+(?:\.\d+)?%|\d+\+|\d+k\+?|\$\d+(?:,\d+)*(?:\.\d+)?|\d+\s*(?:users|times|x|hours|days|months|years|projects))(?!\w)",
        all_bullets_text,
        re.I
    )

    if len(metrics) >= 2:
        score += 10
        feedback.append(f"Quantifiable results found ({', '.join(metrics[:3])}).")
    elif len(metrics) == 1:
        score += 5
        feedback.append(f"Quantifiable metric found: {metrics[0]}. Try adding more numbers.")
    else:
        warnings.append("Include measurable numbers/percentages in your projects (e.g., 'improved speed by 30%').")

    if bullets:
        score += 5

    # 6. Formatting & Cliché check (10 Points)
    entire_text = (summary + " " + all_skills_text + " " + all_bullets_text).lower()
    if entire_text.strip():
        cliches_found = [c for c in CLICHE_WORDS if re.search(r"\b" + re.escape(c) + r"\b", entire_text)]
        if cliches_found:
            score += 6
            warnings.append(f"Try to replace generic buzzwords: {', '.join(cliches_found)}.")
        else:
            score += 10
            feedback.append("No overused buzzwords detected.")

    # Final score cap
    score = max(0, min(100, score))

    if score >= 80:
        grade = "A (ATS Ready)"
        color = "green"
    elif score >= 60:
        grade = "B (Good)"
        color = "blue"
    else:
        grade = "C (Needs Work)"
        color = "red"

    # Optional Job Description Keyword Matcher
    jd_result = None
    if target_jd and target_jd.strip():
        jd_words = list(dict.fromkeys(get_tokens(target_jd)))
        # Remove simple stop words
        stop_words = {"the", "and", "to", "of", "a", "in", "for", "is", "with", "as", "on", "at", "by", "this", "an", "be", "we", "you", "our", "are", "or"}
        filtered_jd = [w for w in jd_words if (w in TECH_WORDS or len(w) > 2) and w not in stop_words]

        resume_tokens = set(get_tokens(entire_text))
        matched = [w for w in filtered_jd if w in resume_tokens]
        missing = [w for w in filtered_jd if w not in resume_tokens and (w in TECH_WORDS or len(w) >= 3)]

        match_pct = int((len(matched) / max(1, len(filtered_jd))) * 100) if filtered_jd else 0

        jd_result = {
            "match_pct": match_pct,
            "matched": matched[:12],
            "missing": missing[:10]
        }

    return {
        "score": score,
        "grade": grade,
        "color": color,
        "feedback": feedback,
        "warnings": warnings,
        "action_verbs": found_verbs,
        "metrics": metrics,
        "jd_result": jd_result
    }
