# templates.py - HTML/CSS templates for live resume preview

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
    if p.get("email"): contacts.append(p["email"])
    if p.get("phone"): contacts.append(p["phone"])
    if p.get("location"): contacts.append(p["location"])
    if p.get("linkedin"): contacts.append(p["linkedin"])
    if p.get("github"): contacts.append(p["github"])
    if p.get("portfolio"): contacts.append(p["portfolio"])
    contact_line = " | ".join(contacts)

    # Choose styling based on template
    font_family = "Times New Roman, serif" if template_name == "Classic" else "Arial, sans-serif"
    header_align = "left" if template_name == "Modern-minimal" else "center"
    accent_color = "#0056b3" if template_name == "Modern-minimal" else "#222222"
    padding = "25px" if template_name == "Compact" else "35px"
    line_height = "1.35" if template_name == "Compact" else "1.5"

    html = f"""
    <div style="font-family: {font_family}; color: #222; background: #fff; padding: {padding}; border: 1px solid #ddd; max-width: 800px; margin: auto; line-height: {line_height};">
        
        <!-- Header -->
        <div style="text-align: {header_align}; margin-bottom: 15px; border-bottom: 2px solid {accent_color}; padding-bottom: 10px;">
            <h1 style="margin: 0; font-size: 24px; color: {accent_color}; text-transform: uppercase;">{p.get('name', 'Your Name')}</h1>
            <div style="font-size: 14px; font-weight: bold; margin-top: 3px; color: #444;">{p.get('title', '')}</div>
            <div style="font-size: 12px; color: #666; margin-top: 5px;">{contact_line}</div>
        </div>

        <!-- Summary -->
        {f'''
        <div style="margin-bottom: 14px;">
            <h3 style="font-size: 13px; text-transform: uppercase; margin: 0 0 4px 0; color: {accent_color}; border-bottom: 1px solid #ccc;">Professional Summary</h3>
            <p style="font-size: 12px; margin: 0; text-align: justify;">{p.get('summary', '')}</p>
        </div>
        ''' if p.get('summary') else ''}

        <!-- Education -->
        {f'''
        <div style="margin-bottom: 14px;">
            <h3 style="font-size: 13px; text-transform: uppercase; margin: 0 0 5px 0; color: {accent_color}; border-bottom: 1px solid #ccc;">Education</h3>
            {"".join([f"""
                <div style="margin-bottom: 6px; font-size: 12px;">
                    <div style="display: flex; justify-content: space-between; font-weight: bold;">
                        <span>{ed.get('degree')} - {ed.get('college')}</span>
                        <span>{ed.get('year')}</span>
                    </div>
                    <div style="display: flex; justify-content: space-between; color: #555;">
                        <span>Location: {ed.get('location')}</span>
                        <span>Score: {ed.get('score')}</span>
                    </div>
                </div>
            """ for ed in edus if ed.get('degree')])}
        </div>
        ''' if any(ed.get('degree') for ed in edus) else ''}

        <!-- Skills -->
        <div style="margin-bottom: 14px;">
            <h3 style="font-size: 13px; text-transform: uppercase; margin: 0 0 5px 0; color: {accent_color}; border-bottom: 1px solid #ccc;">Skills</h3>
            <div style="font-size: 12px;">
                {f"<div><b>Languages:</b> {skills.get('languages')}</div>" if skills.get('languages') else ""}
                {f"<div><b>Frameworks:</b> {skills.get('frameworks')}</div>" if skills.get('frameworks') else ""}
                {f"<div><b>Tools & Databases:</b> {skills.get('tools')}</div>" if skills.get('tools') else ""}
                {f"<div><b>Soft Skills:</b> {skills.get('soft_skills')}</div>" if skills.get('soft_skills') else ""}
            </div>
        </div>

        <!-- Experience -->
        {f'''
        <div style="margin-bottom: 14px;">
            <h3 style="font-size: 13px; text-transform: uppercase; margin: 0 0 5px 0; color: {accent_color}; border-bottom: 1px solid #ccc;">Work Experience</h3>
            {"".join([f"""
                <div style="margin-bottom: 8px; font-size: 12px;">
                    <div style="display: flex; justify-content: space-between; font-weight: bold;">
                        <span>{ex.get('role')} - {ex.get('company')}</span>
                        <span>{ex.get('duration')}</span>
                    </div>
                    <ul style="margin: 3px 0 0 16px; padding: 0;">
                        {"".join([f"<li>{line.strip()}</li>" for line in ex.get('details', '').split(chr(10)) if line.strip()])}
                    </ul>
                </div>
            """ for ex in exps if ex.get('role')])}
        </div>
        ''' if any(ex.get('role') for ex in exps) else ''}

        <!-- Projects -->
        {f'''
        <div style="margin-bottom: 14px;">
            <h3 style="font-size: 13px; text-transform: uppercase; margin: 0 0 5px 0; color: {accent_color}; border-bottom: 1px solid #ccc;">Projects</h3>
            {"".join([f"""
                <div style="margin-bottom: 8px; font-size: 12px;">
                    <div style="display: flex; justify-content: space-between; font-weight: bold;">
                        <span>{pr.get('title')} <span style="font-weight: normal; color: #555;">({pr.get('tech_stack')})</span></span>
                        <span><a href="#" style="color: #0056b3; text-decoration: none;">{pr.get('link', '')}</a></span>
                    </div>
                    <ul style="margin: 3px 0 0 16px; padding: 0;">
                        {"".join([f"<li>{line.strip()}</li>" for line in pr.get('details', '').split(chr(10)) if line.strip()])}
                    </ul>
                </div>
            """ for pr in projs if pr.get('title')])}
        </div>
        ''' if any(pr.get('title') for pr in projs) else ''}

        <!-- Certifications & Achievements -->
        {f'''
        <div style="margin-bottom: 14px;">
            <h3 style="font-size: 13px; text-transform: uppercase; margin: 0 0 5px 0; color: {accent_color}; border-bottom: 1px solid #ccc;">Certifications & Achievements</h3>
            <ul style="margin: 3px 0 0 16px; padding: 0; font-size: 12px;">
                {"".join([f"<li>{c.strip()}</li>" for c in certs if c.strip()])}
                {"".join([f"<li>{a.strip()}</li>" for a in achs if a.strip()])}
            </ul>
        </div>
        ''' if (any(c.strip() for c in certs) or any(a.strip() for a in achs)) else ''}

        <!-- Optional Information -->
        {f'''
        <div style="margin-bottom: 10px;">
            <h3 style="font-size: 13px; text-transform: uppercase; margin: 0 0 5px 0; color: {accent_color}; border-bottom: 1px solid #ccc;">Additional Information</h3>
            <div style="font-size: 12px;">
                {f"<div><b>Languages Known:</b> {opt.get('languages_known')}</div>" if opt.get('languages_known') else ""}
                {f"<div><b>Extracurriculars:</b> {opt.get('extracurricular')}</div>" if opt.get('extracurricular') else ""}
                {f"<div><b>Publications:</b> {opt.get('publications')}</div>" if opt.get('publications') else ""}
            </div>
        </div>
        ''' if any(opt.get(k, '').strip() for k in ['languages_known', 'extracurricular', 'publications']) else ''}

    </div>
    """
    return html
