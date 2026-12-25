from flask import Flask, request, render_template_string, redirect
import sqlite3
from pathlib import Path
app = Flask(__name__)
DB = Path(__file__).with_name('app.db')
STYLE = """<style>body{font:16px system-ui;background:#eef2f7;max-width:900px;margin:40px auto;padding:20px}main,article{background:white;padding:20px;border-radius:12px;margin:12px 0}input,textarea,select,button{font:inherit;padding:10px;margin:6px;max-width:90%}textarea{width:90%;height:110px}button{background:#2455a4;color:white;border:0;border-radius:6px}small{color:#555}</style>"""
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
SKILLS = ['python','java','javascript','typescript','sql','react','node.js','flask','django','git','docker','azure','aws','excel','machine learning','rest api','html','css','linux','testing','pandas']
def skills(text):
    return {s for s in SKILLS if re.search(r'(?<!\w)'+re.escape(s)+r'(?!\w)',text.lower())}
def analyze(resume, job):
    try:
        matrix = TfidfVectorizer(stop_words='english').fit_transform([resume,job])
        score = round(float(cosine_similarity(matrix[0],matrix[1])[0,0])*100,1)
    except ValueError:
        score = 0
    return score, sorted(skills(job)&skills(resume)), sorted(skills(job)-skills(resume))
@app.route('/', methods=['GET','POST'])
def home():
    resume=request.form.get('resume',''); job=request.form.get('job','')
    result=analyze(resume,job) if resume.strip() and job.strip() else None
    return render_template_string(STYLE+"""<h1>Resume Analyzer</h1><main><form method=post><label>Resume text</label><textarea name=resume required>{{resume}}</textarea><label>Job description</label><textarea name=job required>{{job}}</textarea><button>Analyze</button></form></main>{% if result %}<article><h2>Text similarity: {{result[0]}}%</h2><p>Matched skills: {{result[1]|join(', ') or 'None'}}</p><p>Missing keywords: {{result[2]|join(', ') or 'None'}}</p><small>Keyword-based comparison, not a hiring prediction. Text is not stored.</small></article>{% endif %}""",resume=resume,job=job,result=result)

if __name__ == "__main__":
    app.run(port=5000)
