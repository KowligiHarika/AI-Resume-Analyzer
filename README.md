# Resume Analyzer

Paste resume and job description text. Try resume: Python SQL; job: Python React SQL. Uses TF-IDF cosine similarity and a fixed skill dictionary. No PDF parsing or external AI API.

## Windows setup

```powershell
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe app.py
```
Open http://127.0.0.1:5000 in your browser. Stop with Ctrl+C.

## Tests
```powershell
.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.venv\Scripts\python.exe -m pytest
```

## Portfolio
Explain the routes, data flow and limitations. Customize and test before publishing. This is a local learning project, not production software.
## Future Enhancements

- Improve resume analysis accuracy.
- Add personalized skill recommendations.
- Support multiple resume formats.
- Improve the user interface.

## Project Objective

The objective of this project is to help job seekers evaluate their resumes and identify areas for improvement.
