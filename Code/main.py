# ==========================================
# AI BASED CV ANALYZER USING PYTHON + GUI
# SMART ATS RESUME SCREENING SYSTEM
# ==========================================

# INSTALL:
# pip install PyPDF2

# ==========================================
# IMPORT LIBRARIES
# ==========================================

import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter.scrolledtext import ScrolledText
import PyPDF2
import re

# ==========================================
# MAIN WINDOW
# ==========================================

root = tk.Tk()

root.title("AI CV Analyzer")
root.geometry("1000x850")
root.config(bg="#2BC6C1")

# ==========================================
# GLOBAL VARIABLE
# ==========================================

resume_text = ""

# ==========================================
# TITLE
# ==========================================

title = tk.Label(
    root,
    text="AI BASED CV ANALYZER",
    font=("Arial", 28, "bold"),
    bg="#1e1e1e",
    fg="cyan"
)

title.pack(pady=20)

# ==========================================
# JOB DESCRIPTION LABEL
# ==========================================

jd_label = tk.Label(
    root,
    text="Paste Job Description",
    font=("Arial", 16, "bold"),
    bg="#1e1e1e",
    fg="orange"
)

jd_label.pack(pady=5)

# ==========================================
# JOB DESCRIPTION BOX
# ==========================================

jd_box = ScrolledText(
    root,
    width=90,
    height=8,
    font=("Consolas", 11),
    bg="#252526",
    fg="white",
    insertbackground="white"
)

jd_box.pack(pady=10)

# ==========================================
# RESULT LABEL
# ==========================================

result_label = tk.Label(
    root,
    text="Analysis Result",
    font=("Arial", 16, "bold"),
    bg="#1e1e1e",
    fg="lime"
)

result_label.pack(pady=5)

# ==========================================
# RESULT BOX
# ==========================================

result_box = ScrolledText(
    root,
    width=90,
    height=14,
    font=("Consolas", 11),
    bg="#252526",
    fg="white",
    insertbackground="white"
)

result_box.pack(pady=10)

# ==========================================
# PDF TEXT EXTRACTION
# ==========================================

def extract_text_from_pdf(pdf_path):

    text = ""

    try:

        with open(pdf_path, "rb") as file:

            reader = PyPDF2.PdfReader(file)

            for page in reader.pages:

                extracted = page.extract_text()

                if extracted:
                    text += extracted

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )

    return text.lower()

# ==========================================
# UPLOAD RESUME FUNCTION
# ==========================================

def upload_resume():

    global resume_text

    file_path = filedialog.askopenfilename(
        filetypes=[("PDF Files", "*.pdf")]
    )

    if file_path:

        resume_text = extract_text_from_pdf(file_path)

        messagebox.showinfo(
            "Success",
            "Resume Uploaded Successfully"
        )

# ==========================================
# ANALYZE RESUME FUNCTION
# ==========================================

def analyze_resume():

    global resume_text

    # ======================================
    # CHECK RESUME
    # ======================================

    if resume_text == "":

        messagebox.showwarning(
            "Warning",
            "Please Upload Resume First"
        )

        return

    # ======================================
    # GET JOB DESCRIPTION
    # ======================================

    job_description = jd_box.get(
        "1.0",
        tk.END
    ).lower()

    if job_description.strip() == "":

        messagebox.showwarning(
            "Warning",
            "Please Paste Job Description"
        )

        return

    # ======================================
    # CLEAR RESULT BOX
    # ======================================

    result_box.delete("1.0", tk.END)

    # ======================================
    # CLEAN TEXT
    # ======================================

    clean_resume = re.sub(
        r"[^a-zA-Z0-9+# ]",
        " ",
        resume_text.lower()
    )

    clean_jd = re.sub(
        r"[^a-zA-Z0-9+# ]",
        " ",
        job_description.lower()
    )

    # ======================================
    # SMART SKILLS DATABASE
    # ======================================

    all_skills = [

        # DATA SCIENCE
        "python",
        "sql",
        "excel",
        "power bi",
        "tableau",
        "machine learning",
        "deep learning",
        "tensorflow",
        "numpy",
        "pandas",
        "matplotlib",
        "seaborn",
        "statistics",
        "data analysis",
        "data visualization",
        "scikit learn",

        # WEB DEVELOPMENT
        "html",
        "css",
        "javascript",
        "react",
        "bootstrap",
        "django",
        "flask",

        # DATABASE
        "mysql",
        "mongodb",

        # PROGRAMMING
        "api",
        "java",
        "c++",
        "git",
        "github",

        # COPY EDITING
        "copy editing",
        "proofreading",
        "grammar checking",
        "content editing",
        "line editing",
        "fact checking",
        "style guide adherence",
        "ap style",
        "chicago manual of style",
        "seo writing",
        "content review",
        "attention to detail",
        "editing tools",
        "microsoft word",
        "google docs",
        "communication skills",
        "time management",
        "quality assurance",
        "creative writing",
        "technical editing",
        "error detection"
    ]

    # ======================================
    # SKILL ALIAS / SYNONYMS
    # ======================================

    skill_alias = {

        "ml": "machine learning",
        "ai": "artificial intelligence",
        "powerbi": "power bi",
        "js": "javascript",
        "py": "python",
        "tf": "tensorflow"
    }

    # ======================================
    # ADD ALIAS WORDS
    # ======================================

    for alias, original in skill_alias.items():

        if alias in clean_jd:

            clean_jd += " " + original

        if alias in clean_resume:

            clean_resume += " " + original

    # ======================================
    # REQUIRED SKILLS
    # ======================================

    required_skills = list(set([

        skill for skill in all_skills

        if re.search(
            r'\b' + re.escape(skill) + r'\b',
            clean_jd
        )

    ]))

    # ======================================
    # MATCHED SKILLS
    # ======================================

    matched_skills = list(set([

        skill for skill in required_skills

        if re.search(
            r'\b' + re.escape(skill) + r'\b',
            clean_resume
        )

    ]))

    # ======================================
    # MISSING SKILLS
    # ======================================

    missing_skills = list(
        set(required_skills) - set(matched_skills)
    )

    # ======================================
    # SORT SKILLS
    # ======================================

    required_skills.sort()
    matched_skills.sort()
    missing_skills.sort()

    # ======================================
    # SCORE CALCULATION
    # ======================================

    if len(required_skills) > 0:

        score = int(
            (len(matched_skills) / len(required_skills)) * 100
        )

    else:

        score = 0

    # ======================================
    # PERFORMANCE
    # ======================================

    if score >= 80:
        performance = "Excellent Resume"

    elif score >= 60:
        performance = "Good Resume"

    elif score >= 40:
        performance = "Average Resume"

    else:
        performance = "Need Improvement"

    # ======================================
    # DISPLAY RESULT
    # ======================================

    result_box.insert(
        tk.END,
        "\n========== CV ANALYSIS REPORT ==========\n\n"
    )

    result_box.insert(
        tk.END,
        f"ATS Match Score : {score}%\n\n"
    )

    result_box.insert(
        tk.END,
        f"Performance     : {performance}\n\n"
    )

    result_box.insert(
        tk.END,
        "========== REQUIRED SKILLS ==========\n"
    )

    if len(required_skills) > 0:

        for skill in required_skills:

            result_box.insert(
                tk.END,
                f"• {skill}\n"
            )

    else:

        result_box.insert(
            tk.END,
            "No Skills Found\n"
        )

    result_box.insert(
        tk.END,
        "\n========== MATCHED SKILLS ==========\n"
    )

    if len(matched_skills) > 0:

        for skill in matched_skills:

            result_box.insert(
                tk.END,
                f"✔ {skill}\n"
            )

    else:

        result_box.insert(
            tk.END,
            "No Matching Skills Found\n"
        )

    result_box.insert(
        tk.END,
        "\n========== MISSING SKILLS ==========\n"
    )

    if len(missing_skills) > 0:

        for skill in missing_skills:

            result_box.insert(
                tk.END,
                f"✘ {skill}\n"
            )

    else:

        result_box.insert(
            tk.END,
            "No Missing Skills\n"
        )

    result_box.insert(
        tk.END,
        "\n=====================================\n"
    )

# ==========================================
# BUTTON FRAME
# ==========================================

button_frame = tk.Frame(
    root,
    bg="#1e1e1e"
)

button_frame.pack(pady=15)

# ==========================================
# UPLOAD BUTTON
# ==========================================

upload_btn = tk.Button(
    button_frame,
    text="Upload Resume",
    font=("Arial", 14, "bold"),
    bg="lightblue",
    fg="black",
    width=20,
    height=2,
    command=upload_resume
)

upload_btn.grid(
    row=0,
    column=0,
    padx=20
)

# ==========================================
# ANALYZE BUTTON
# ==========================================

analyze_btn = tk.Button(
    button_frame,
    text="Analyze Resume",
    font=("Arial", 14, "bold"),
    bg="pink",
    fg="black",
    width=20,
    height=2,
    command=analyze_resume
)

analyze_btn.grid(
    row=0,
    column=1,
    padx=20
)

# ==========================================
# FOOTER
# ==========================================

footer = tk.Label(
    root,
    text="SMART ATS Resume Screening System Using Python",
    font=("Arial", 10),
    bg="#1e1e1e",
    fg="white"
)

footer.pack(pady=10)

# ==========================================
# RUN APPLICATION
# ==========================================

root.mainloop()
