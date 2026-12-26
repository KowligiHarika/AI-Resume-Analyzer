# AI Resume Analyzer

🚀 **Live Demo:** https://ai-resume-analyzer-z7gy.onrender.com

**Preview deployment:** https://ai-resume-analyzer-preview.onrender.com (branch: `improve-skill-matching`)

Paste your resume text and a job description to compare them. The analyzer reports a separate **Skill Match %** and **Text Similarity %**, lists matched and missing skills, and provides suggestions. It uses a curated skill dictionary and TF-IDF cosine similarity. It does not store submitted resume text and is not an ATS score or a hiring prediction.

## Windows setup

```powershell
py -m venv .venv
.venv\\Scripts\\python.exe -m pip install -r requirements.txt
.venv\\Scripts\\python.exe app.py
```

Open http://127.0.0.1:5000 in your browser. Stop with Ctrl+C.

## Tests

```powershell
.venv\\Scripts\\python.exe -m pip install -r requirements-dev.txt
.venv\\Scripts\\python.exe -m pytest
```

## Portfolio

Explain the routes, data flow and limitations. Customize and test before publishing. This is a learning project; review its limitations before relying on its results.

## Future Enhancements

- Support multiple resume formats.
- Expand and maintain the skill dictionary.
- Improve the user interface and accessibility.

## Project Objective

Help job seekers compare their resume content with a job description and identify skills they may want to highlight or develop.
