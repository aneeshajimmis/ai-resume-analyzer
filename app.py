# =============================
# Project 1: AI Resume Analyzer (Rule-Based Version)
# Author: Aneesha Jimmis
# =============================
# This version does NOT use AI yet.
# It uses simple keyword matching to:
# 1. Extract skills
# 2. Calculate match percentage
# 3. Show missing skills

from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Resume Analyzer</title>
</head>
<body style="font-family: Arial; margin: 40px;">
    <h2>AI Resume Analyzer</h2>

    <form method="post">
        <label><b>Paste Resume Text:</b></label><br>
        <textarea name="resume" rows="10" cols="80"></textarea><br><br>

        <label><b>Paste Job Description:</b></label><br>
        <textarea name="job" rows="10" cols="80"></textarea><br><br>

        <button type="submit">Analyze</button>
    </form>

    {% if match %}
        <h3>Results</h3>
        <p><b>Match Percentage:</b> {{ match }}%</p>
        <p><b>Matched Skills:</b> {{ matched }}</p>
        <p><b>Missing Skills:</b> {{ missing }}</p>
        
        <h3>AI Feedback</h3>
        <p style="background:#f4f4f4; padding:10px;">{{ feedback }}</p>
    {% endif %}
</body>
</html>
"""

# Simple skill list (we can expand later)
SKILLS = [
    "python", "machine learning", "ai", "data analysis",
    "sql", "flask", "nlp", "deep learning",
    "javascript", "html", "css"
]

@app.route('/', methods=['GET', 'POST'])
def index():
    match = None
    matched = []
    missing = []

    if request.method == 'POST':
        resume = request.form.get('resume', '').lower()
        job = request.form.get('job', '').lower()

        for skill in SKILLS:
            if skill in job:
                if skill in resume:
                    matched.append(skill)
                else:
                    missing.append(skill)

        if len(matched) + len(missing) > 0:
            match = int((len(matched) / (len(matched) + len(missing))) * 100)
        else:
            match = 0

        feedback = ai_feedback(resume, job, matched, missing)

    return render_template_string(
        HTML_TEMPLATE,
        match=match,
        matched=", ".join(matched) if matched else "None",
        missing=", ".join(missing) if missing else "None",
        feedback=feedback if match is not None else ""
    )




# -----------------------------
# STEP 4: Add GenAI (LLM Feedback)
# -----------------------------
# This version uses OpenAI-compatible API style.
# We will keep it OPTIONAL so the app still works
# even if no API key is provided.

import os

try:
    from openai import OpenAI
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
except Exception:
    client = None


def ai_feedback(resume, job, matched, missing):
    if not matched:
        return (
            "Your resume currently does not match the key requirements. "
            "Try adding relevant technical skills and project experience."
        )

    feedback = (
        "Good progress! Your resume matches important skills such as "
        f"{', '.join(matched)}. "
    )

    if missing:
        feedback += (
            "To improve your chances, consider learning or highlighting "
            f"{', '.join(missing)}. "
        )

    feedback += (
        "Adding real-world projects and measurable outcomes will further "
        "strengthen your profile."
    )

    return feedback


if __name__ == '__main__':
    app.run(debug=True)
