# templates.py - HTML/CSS templates for live resume preview

from html import escape

def _esc(val):
    """Safely escape text for HTML display"""
    return escape(str(val or ""))

def render_preview(resume, template_name="Classic"):
    """Generates simple, clean HTML for resume preview"""
    p = resume.get("personal", {})
    edus = resume.get("education", [])
    skills = resume.get("skills", {})
    exps = resume.get("experience", [])
    projs = resume.get("projects", [])
    certs = resume.get("certifications", [])
    achs = resume.get("achievements", [])
    opt = resume.get("optional", {})

    # Contact line
    contacts = []
    for key in ["email", "phone", "location", "linkedin", "github", "portfolio"]:
        val = (p.get(key) or "").strip()
        if val:
            contacts.append(_esc(val))
    contact_line = " | ".join(contacts)

    # Choose styling based on template
    font_family = "Times New Roman, serif" if template_name == "Classic" else "Arial, sans-serif"
    header_align = "left" if template_name == "Modern-minimal" else "center"
    accent_color = "#0056b3" if template_name == "Modern-minimal" else "#222222"
    padding = "25px" if template_name == "Compact" else "35px"
    line_height = "1.35" if template_name == "Compact" else "1.5"

    display_name = _esc((p.get("name") or "").strip() or "Your Name")
    display_title = _esc((p.get("title") or "").strip())
    summary_text = _esc((p.get("summary") or "").strip())

    html = f"""
    <div style="font-family: {font_family}; color: #222; background: #fff; padding: {padding}; border: 1px solid #ddd; max-width: 800px; margin: auto; line-height: {line_height};">
        
        <!-- Header -->
        <div style="text-align: {header_align}; margin-bottom: 15px; border-bottom: 2px solid {accent_color}; padding-bottom: 10px;">
            <h1 style="margin: 0; font-size: 24px; color: {accent_color}; text-transform: uppercase;">{display_name}</h1>
            <div style="font-size: 14px; font-weight: bold; margin-top: 3px; color: #444;">{display_title}</div>
            <div style="font-size: 12px; color: #666; margin-top: 5px;">{contact_line}</div>
        </div>

        <!-- Summary -->
        {f'''
        <div style="margin-bottom: 14px;">
            <h3 style="font-size: 13px; text-transform: uppercase; margin: 0 0 4px 0; color: {accent_color}; border-bottom: 1px solid #ccc;">Professional Summary</h3>
            <p style="font-size: 12px; margin: 0; text-align: justify;">{summary_text}</p>
        </div>
        ''' if summary_text else ''}

        <!-- Education -->
        {f'''
        <div style="margin-bottom: 14px;">
            <h3 style="font-size: 13px; text-transform: uppercase; margin: 0 0 5px 0; color: {accent_color}; border-bottom: 1px solid #ccc;">Education</h3>
            {"".join([f"""
                <div style="margin-bottom: 6px; font-size: 12px;">
                    <div style="display: flex; justify-content: space-between; font-weight: bold;">
                        <span>{_esc(ed.get('degree'))} - {_esc(ed.get('college'))}</span>
                        <span>{_esc(ed.get('year'))}</span>
                    </div>
                    <div style="display: flex; justify-content: space-between; color: #555;">
                        <span>{_esc(ed.get('location'))}</span>
                        <span>{f"Score: {_esc(ed.get('score'))}" if (ed.get('score') or '').strip() else ""}</span>
                    </div>
                </div>
            """ for ed in edus if (ed.get('degree') or '').strip()])}
        </div>
        ''' if any((ed.get('degree') or '').strip() for ed in edus) else ''}

        <!-- Skills -->
        {f'''
        <div style="margin-bottom: 14px;">
            <h3 style="font-size: 13px; text-transform: uppercase; margin: 0 0 5px 0; color: {accent_color}; border-bottom: 1px solid #ccc;">Skills</h3>
            <div style="font-size: 12px;">
                {f"<div><b>Languages:</b> {_esc(skills.get('languages'))}</div>" if (skills.get('languages') or '').strip() else ""}
                {f"<div><b>Frameworks:</b> {_esc(skills.get('frameworks'))}</div>" if (skills.get('frameworks') or '').strip() else ""}
                {f"<div><b>Tools & Databases:</b> {_esc(skills.get('tools'))}</div>" if (skills.get('tools') or '').strip() else ""}
                {f"<div><b>Soft Skills:</b> {_esc(skills.get('soft_skills'))}</div>" if (skills.get('soft_skills') or '').strip() else ""}
            </div>
        </div>
        ''' if any((skills.get(k) or '').strip() for k in ['languages', 'frameworks', 'tools', 'soft_skills']) else ''}

        <!-- Experience -->
        {f'''
        <div style="margin-bottom: 14px;">
            <h3 style="font-size: 13px; text-transform: uppercase; margin: 0 0 5px 0; color: {accent_color}; border-bottom: 1px solid #ccc;">Work Experience</h3>
            {"".join([f"""
                <div style="margin-bottom: 8px; font-size: 12px;">
                    <div style="display: flex; justify-content: space-between; font-weight: bold;">
                        <span>{_esc(ex.get('role'))} - {_esc(ex.get('company'))}{f", {_esc(ex.get('location'))}" if (ex.get('location') or '').strip() else ""}</span>
                        <span>{_esc(ex.get('duration'))}</span>
                    </div>
                    <ul style="margin: 3px 0 0 16px; padding: 0;">
                        {"".join([f"<li>{_esc(line.strip())}</li>" for line in (ex.get('details') or '').split(chr(10)) if line.strip()])}
                    </ul>
                </div>
            """ for ex in exps if (ex.get('role') or '').strip()])}
        </div>
        ''' if any((ex.get('role') or '').strip() for ex in exps) else ''}

        <!-- Projects -->
        {f'''
        <div style="margin-bottom: 14px;">
            <h3 style="font-size: 13px; text-transform: uppercase; margin: 0 0 5px 0; color: {accent_color}; border-bottom: 1px solid #ccc;">Projects</h3>
            {"".join([f"""
                <div style="margin-bottom: 8px; font-size: 12px;">
                    <div style="display: flex; justify-content: space-between; font-weight: bold;">
                        <span>{_esc(pr.get('title'))}{f" <span style='font-weight: normal; color: #555;'>({_esc(pr.get('tech_stack'))})</span>" if (pr.get('tech_stack') or '').strip() else ""}</span>
                        <span style="color: #0056b3; font-weight: normal;">{_esc(pr.get('link'))}</span>
                    </div>
                    <ul style="margin: 3px 0 0 16px; padding: 0;">
                        {"".join([f"<li>{_esc(line.strip())}</li>" for line in (pr.get('details') or '').split(chr(10)) if line.strip()])}
                    </ul>
                </div>
            """ for pr in projs if (pr.get('title') or '').strip()])}
        </div>
        ''' if any((pr.get('title') or '').strip() for pr in projs) else ''}

        <!-- Certifications & Achievements -->
        {f'''
        <div style="margin-bottom: 14px;">
            <h3 style="font-size: 13px; text-transform: uppercase; margin: 0 0 5px 0; color: {accent_color}; border-bottom: 1px solid #ccc;">Certifications & Achievements</h3>
            <ul style="margin: 3px 0 0 16px; padding: 0; font-size: 12px;">
                {"".join([f"<li>{_esc(c.strip())}</li>" for c in certs if c.strip()])}
                {"".join([f"<li>{_esc(a.strip())}</li>" for a in achs if a.strip()])}
            </ul>
        </div>
        ''' if (any(c.strip() for c in certs) or any(a.strip() for a in achs)) else ''}

        <!-- Optional Information -->
        {f'''
        <div style="margin-bottom: 10px;">
            <h3 style="font-size: 13px; text-transform: uppercase; margin: 0 0 5px 0; color: {accent_color}; border-bottom: 1px solid #ccc;">Additional Information</h3>
            <div style="font-size: 12px;">
                {f"<div><b>Languages Known:</b> {_esc(opt.get('languages_known'))}</div>" if (opt.get('languages_known') or '').strip() else ""}
                {f"<div><b>Extracurriculars:</b> {_esc(opt.get('extracurricular'))}</div>" if (opt.get('extracurricular') or '').strip() else ""}
                {f"<div><b>Publications:</b> {_esc(opt.get('publications'))}</div>" if (opt.get('publications') or '').strip() else ""}
            </div>
        </div>
        ''' if any((opt.get(k) or '').strip() for k in ['languages_known', 'extracurricular', 'publications']) else ''}

    </div>
    """
    return html
