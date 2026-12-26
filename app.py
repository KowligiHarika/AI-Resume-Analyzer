import re
from flask import Flask, request, render_template_string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

SKILL_ALIASES = {
    "Python": ["python"],
    "Java": ["java"],
    "JavaScript": ["javascript", "js"],
    "TypeScript": ["typescript", "ts"],
    "HTML": ["html"],
    "CSS": ["css"],
    "SQL": ["sql"],
    "MySQL": ["mysql"],
    "PostgreSQL": ["postgresql", "postgres"],
    "MongoDB": ["mongodb"],
    "Flask": ["flask"],
    "Django": ["django"],
    "FastAPI": ["fastapi"],
    "React": ["react", "react.js"],
    "Node.js": ["node.js", "nodejs"],
    "REST API": ["rest api", "restful api"],
    "Git": ["git"],
    "GitHub": ["github"],
    "Docker": ["docker"],
    "Kubernetes": ["kubernetes"],
    "Azure": ["azure"],
    "AWS": ["aws", "amazon web services"],
    "Linux": ["linux"],
    "Excel": ["excel", "ms excel"],
    "Machine Learning": ["machine learning", "ml"],
    "Deep Learning": ["deep learning"],
    "Pandas": ["pandas"],
    "NumPy": ["numpy"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "Data Structures": ["data structures", "ds"],
    "Algorithms": ["algorithms", "algorithm"],
    "Testing": ["testing", "unit testing", "pytest"],
    "Debugging": ["debugging", "debug"],
    "OOP": ["object-oriented programming", "oops", "oop"],
    "Communication": ["communication", "communication skills"],
    "Problem Solving": ["problem solving", "problem-solving"],
    "Teamwork": ["teamwork", "team work"],
}

def contains_term(text, term):
    pattern = r"(?<![a-z0-9])" + re.escape(term.lower()) + r"(?![a-z0-9])"
    return re.search(pattern, text.lower()) is not None

def detect_skills(text):
    found = set()
    for skill, aliases in SKILL_ALIASES.items():
        if any(contains_term(text, alias) for alias in aliases):
            found.add(skill)
    return found

def analyze(resume, job):
    resume_skills = detect_skills(resume)
    job_skills = detect_skills(job)
    matched = sorted(resume_skills & job_skills)
    missing = sorted(job_skills - resume_skills)
    skill_match = round(len(matched) / len(job_skills) * 100, 1) if job_skills else 0.0

    try:
        matrix = TfidfVectorizer(stop_words="english").fit_transform([resume, job])
        similarity = round(float(cosine_similarity(matrix[0], matrix[1])[0, 0]) * 100, 1)
    except ValueError:
        similarity = 0.0

    tips = []
    if missing:
        tips.append("If you genuinely have these skills, add them to the relevant project or experience descriptions: " + ", ".join(missing[:8]) + ".")
    if not resume_skills:
        tips.append("Add a clearly labelled Skills section with technologies you can confidently discuss.")
    if len(resume.split()) < 40:
        tips.append("Include more detail about projects, your contributions, and measurable outcomes.")
    if not tips:
        tips.append("Your detected skills cover the skills listed in this job description. Tailor your project bullets to the role.")
    return skill_match, similarity, matched, missing, tips

PAGE = """
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI Resume Analyzer</title>
<style>
*{box-sizing:border-box}body{font:16px system-ui,sans-serif;background:#f2f5fa;color:#172033;margin:0;padding:24px}
.wrap{max-width:900px;margin:24px auto}header,section{background:white;padding:24px;border-radius:14px;margin-bottom:18px;box-shadow:0 3px 14px #17203310}
h1{margin:0 0 8px;color:#183b70}p{line-height:1.5}.muted{color:#596579}
label{display:block;font-weight:650;margin:16px 0 7px}textarea{width:100%;min-height:155px;padding:12px;border:1px solid #cbd3df;border-radius:9px;font:15px system-ui;resize:vertical}
button{margin-top:16px;background:#2455a4;color:white;border:0;border-radius:9px;padding:12px 20px;font:600 16px system-ui;cursor:pointer}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px}.metric{background:#f1f5fb;padding:16px;border-radius:10px}.metric strong{display:block;font-size:28px;color:#183b70}
ul{padding-left:22px;line-height:1.7}.tag{display:inline-block;background:#e8f3eb;color:#205b36;padding:5px 9px;border-radius:20px;margin:4px 4px 4px 0}
.missing{background:#fff0ed;color:#923c2d}.note{font-size:13px;color:#596579}
@media(max-width:600px){body{padding:12px}.wrap{margin:10px auto}header,section{padding:17px}}
</style>
</head>
<body><div class="wrap">
<header><h1>AI Resume Analyzer</h1><p class="muted">Compare your resume with a job description, identify relevant skills, and find areas to improve.</p>
<form method="post">
<label for="resume">Resume text</label><textarea id="resume" name="resume" required>{{ resume }}</textarea>
<label for="job">Job description</label><textarea id="job" name="job" required>{{ job }}</textarea>
<button type="submit">Analyze resume</button>
</form></header>
{% if result %}
<section><h2>Analysis results</h2><div class="grid">
<div class="metric"><span>Skill match</span><strong>{{ result[0] }}%</strong><small>Based on detected skills</small></div>
<div class="metric"><span>Text similarity</span><strong>{{ result[1] }}%</strong><small>TF-IDF text similarity</small></div>
</div>
<h3>Matched skills ({{ result[2]|length }})</h3>
{% if result[2] %}{% for skill in result[2] %}<span class="tag">{{ skill }}</span>{% endfor %}{% else %}<p>None detected from the supported skill list.</p>{% endif %}
<h3>Skills to consider ({{ result[3]|length }})</h3>
{% if result[3] %}{% for skill in result[3] %}<span class="tag missing">{{ skill }}</span>{% endfor %}{% else %}<p>No missing skills detected from the supported list.</p>{% endif %}
<h3>Suggestions</h3><ul>{% for tip in result[4] %}<li>{{ tip }}</li>{% endfor %}</ul>
<p class="note">This is a keyword-based aid, not an ATS score or a hiring prediction. Only include skills you genuinely have. Resume text is processed for this request and is not stored by this app.</p>
</section>
{% endif %}
</div></body></html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    resume = request.form.get("resume", "")
    job = request.form.get("job", "")
    result = analyze(resume, job) if resume.strip() and job.strip() else None
    return render_template_string(PAGE, resume=resume, job=job, result=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
