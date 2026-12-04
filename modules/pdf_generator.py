# pdf_generator.py - Generates clean, single-column ATS-friendly PDF using FPDF

from fpdf import FPDF
from fpdf.enums import XPos, YPos

def clean(text):
    """Replaces special unicode characters with simple ASCII characters"""
    if not text:
        return ""
    replacements = {
        "\u2013": "-", "\u2014": "--", "\u2018": "'", "\u2019": "'",
        "\u201c": '"', "\u201d": '"', "\u2022": "-", "\u2026": "...",
        "•": "-", "–": "-", "—": "--", "’": "'", "‘": "'", "“": '"', "”": '"'
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    return text.encode("latin-1", "replace").decode("latin-1")

class ResumePDF(FPDF):
    def __init__(self, template="Classic"):
        super().__init__(orientation="P", unit="mm", format="A4")
        self.template = template

        # Configure fonts and margins based on template
        if template == "Compact":
            self.set_margins(14, 12, 14)
            self.set_auto_page_break(auto=True, margin=12)
            self.font_family = "Helvetica"
            self.line_height = 4.0
            self.primary_color = (30, 41, 59)
        elif template == "Modern-minimal":
            self.set_margins(16, 15, 16)
            self.set_auto_page_break(auto=True, margin=14)
            self.font_family = "Helvetica"
            self.line_height = 4.3
            self.primary_color = (0, 86, 179)
        else:  # Classic
            self.set_margins(18, 16, 18)
            self.set_auto_page_break(auto=True, margin=15)
            self.font_family = "Times"
            self.line_height = 4.5
            self.primary_color = (34, 34, 34)

    def add_heading(self, title):
        """Draws standard uppercase section heading with a divider line"""
        self.ln(2)
        self.set_font(self.font_family, "B", 10.5)
        self.set_text_color(*self.primary_color)
        self.cell(0, 5, clean(title.upper()), new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        # Line separator
        self.set_draw_color(200, 200, 200)
        self.set_line_width(0.3)
        y = self.get_y()
        self.line(self.get_x(), y, self.w - self.r_margin, y)
        self.ln(2)
        self.set_text_color(30, 30, 30)

    def write_row(self, left_text, right_text="", left_style="B", right_style="", right_color=(90, 90, 90), left_size=9, right_size=8.5):
        """Prints a left/right header row without overlapping long text"""
        usable_w = self.w - self.l_margin - self.r_margin
        self.set_font(self.font_family, right_style, right_size)
        right_w = self.get_string_width(right_text) + 4 if right_text else 0

        self.set_font(self.font_family, left_style, left_size)
        left_w = self.get_string_width(left_text)

        if right_text and left_w + right_w <= usable_w:
            self.cell(usable_w - right_w, self.line_height, left_text, align="L")
            self.set_font(self.font_family, right_style, right_size)
            self.set_text_color(*right_color)
            self.cell(right_w, self.line_height, right_text, new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="R")
        else:
            self.multi_cell(0, self.line_height, left_text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            if right_text:
                self.set_font(self.font_family, right_style, right_size)
                self.set_text_color(*right_color)
                self.cell(0, self.line_height - 0.5, right_text, new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="L")

        self.set_text_color(30, 30, 30)

def generate_pdf(resume, template_name="Classic"):
    """Creates the ATS-friendly PDF and returns bytes"""
    p = resume.get("personal", {})
    edus = resume.get("education", [])
    skills = resume.get("skills", {})
    exps = resume.get("experience", [])
    projs = resume.get("projects", [])
    certs = resume.get("certifications", [])
    achs = resume.get("achievements", [])
    opt = resume.get("optional", {})

    pdf = ResumePDF(template=template_name)
    pdf.add_page()

    name = clean((p.get("name") or "").strip() or "Your Name")
    title = clean((p.get("title") or "").strip())

    # Metadata
    pdf.set_title(f"{name} Resume")
    pdf.set_author(name)

    # 1. Header (Name, Title, and Contact Info in body)
    if template_name == "Modern-minimal":
        pdf.set_font(pdf.font_family, "B", 18)
        pdf.set_text_color(*pdf.primary_color)
        pdf.cell(0, 7, name, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        if title:
            pdf.set_font(pdf.font_family, "B", 11)
            pdf.set_text_color(80, 80, 80)
            pdf.cell(0, 5, title, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    else:
        pdf.set_font(pdf.font_family, "B", 18)
        pdf.set_text_color(20, 20, 20)
        pdf.cell(0, 7, name, new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")

        if title:
            pdf.set_font(pdf.font_family, "B", 11)
            pdf.set_text_color(*pdf.primary_color)
            pdf.cell(0, 5, title, new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")

    # Contacts list
    contacts = []
    for k in ["email", "phone", "location", "linkedin", "github", "portfolio"]:
        val = (p.get(k) or "").strip()
        if val:
            contacts.append(val)

    contact_str = clean(" | ".join(contacts))
    if contact_str:
        pdf.set_font(pdf.font_family, "", 8.5)
        pdf.set_text_color(100, 100, 100)
        align = "L" if template_name == "Modern-minimal" else "C"
        pdf.multi_cell(0, 4.5, contact_str, new_x=XPos.LMARGIN, new_y=YPos.NEXT, align=align)
    pdf.ln(1)

    # 2. Professional Summary
    summary = clean((p.get("summary") or "").strip())
    if summary:
        pdf.add_heading("Professional Summary")
        pdf.set_font(pdf.font_family, "", 9)
        pdf.set_text_color(30, 30, 30)
        pdf.multi_cell(0, pdf.line_height, summary, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    # 3. Education
    valid_edus = [e for e in edus if (e.get("degree") or "").strip()]
    if valid_edus:
        pdf.add_heading("Education")
        for ed in valid_edus:
            deg = clean(ed.get("degree", ""))
            coll = clean(ed.get("college", ""))
            loc = clean(ed.get("location", ""))
            year = clean(ed.get("year", ""))
            score = clean(ed.get("score", ""))

            pdf.write_row(deg, year, left_style="B", right_style="", right_color=(90, 90, 90))
            coll_text = f"{coll}" + (f", {loc}" if loc else "")
            score_text = f"Score: {score}" if score else ""
            if coll_text or score_text:
                pdf.write_row(coll_text, score_text, left_style="I", right_style="B", right_color=(30, 30, 30), left_size=8.5, right_size=8.5)
            pdf.ln(0.5)

    # 4. Skills
    has_skills = any((skills.get(k) or "").strip() for k in ["languages", "frameworks", "tools", "soft_skills"])
    if has_skills:
        pdf.add_heading("Skills")
        category_list = [
            ("Languages", skills.get("languages", "")),
            ("Frameworks", skills.get("frameworks", "")),
            ("Tools & Databases", skills.get("tools", "")),
            ("Soft Skills", skills.get("soft_skills", ""))
        ]
        for label, val in category_list:
            if (val or "").strip():
                pdf.set_font(pdf.font_family, "B", 8.5)
                pdf.write(pdf.line_height, f"- {label}: ")
                pdf.set_font(pdf.font_family, "", 8.5)
                pdf.write(pdf.line_height, f"{clean(val.strip())}\n")
        pdf.ln(1)

    # 5. Experience
    valid_exps = [e for e in exps if (e.get("role") or "").strip()]
    if valid_exps:
        pdf.add_heading("Work Experience")
        for e in valid_exps:
            role = clean(e.get("role", ""))
            comp = clean(e.get("company", ""))
            dur = clean(e.get("duration", ""))
            loc = clean(e.get("location", ""))

            header = f"{role} - {comp}" if comp else role
            if loc:
                header += f" ({loc})"
            pdf.write_row(header, dur, left_style="B", right_style="", right_color=(90, 90, 90))

            for line in (e.get("details") or "").split("\n"):
                if line.strip():
                    pdf.set_font(pdf.font_family, "", 8.5)
                    pdf.multi_cell(0, pdf.line_height - 0.3, f"  - {clean(line.strip())}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            pdf.ln(1)

    # 6. Projects
    valid_projs = [pr for pr in projs if (pr.get("title") or "").strip()]
    if valid_projs:
        pdf.add_heading("Projects")
        for pr in valid_projs:
            title_txt = clean(pr.get("title", ""))
            tech = clean(pr.get("tech_stack", ""))
            link = clean(pr.get("link", ""))

            header_text = f"{title_txt}" + (f" ({tech})" if tech else "")
            pdf.write_row(header_text, link, left_style="B", right_style="I", right_color=(0, 86, 179), left_size=9, right_size=8)

            for line in (pr.get("details") or "").split("\n"):
                if line.strip():
                    pdf.set_font(pdf.font_family, "", 8.5)
                    pdf.multi_cell(0, pdf.line_height - 0.3, f"  - {clean(line.strip())}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            pdf.ln(1)

    # 7. Certifications & Achievements
    valid_certs = [c.strip() for c in certs if c.strip()]
    valid_achs = [a.strip() for a in achs if a.strip()]
    if valid_certs or valid_achs:
        pdf.add_heading("Certifications & Achievements")
        for item in valid_certs + valid_achs:
            pdf.set_font(pdf.font_family, "", 8.5)
            pdf.multi_cell(0, pdf.line_height - 0.3, f"  - {clean(item)}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(1)

    # 8. Optional Extra
    extra_items = []
    if (opt.get("languages_known") or "").strip():
        extra_items.append(f"Languages: {opt['languages_known'].strip()}")
    if (opt.get("extracurricular") or "").strip():
        extra_items.append(f"Extracurricular: {opt['extracurricular'].strip()}")
    if (opt.get("publications") or "").strip():
        extra_items.append(f"Publications: {opt['publications'].strip()}")

    if extra_items:
        pdf.add_heading("Additional Information")
        for item in extra_items:
            pdf.set_font(pdf.font_family, "", 8.5)
            pdf.multi_cell(0, pdf.line_height - 0.3, f"  - {clean(item)}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    return bytes(pdf.output())
