from flask import Flask, render_template, request
import PyPDF2

app = Flask(__name__)

skills_list = ["python", "java", "sql", "machine learning", "html", "css", "flask"]

@app.route('/', methods=['GET', 'POST'])
def home():
    match_score = 0
    found = []
    missing = []
    suggestions = []

    if request.method == 'POST':
        file = request.files['resume']
        jd = request.form['jd'].lower()

        pdf_reader = PyPDF2.PdfReader(file)
        text = ""

        for page in pdf_reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted.lower()

        # ✅ Step 1: Find skills present in JD
        jd_skills = []
        for skill in skills_list:
            if skill in jd:
                jd_skills.append(skill)

        # ✅ Step 2: Compare with resume
        for skill in jd_skills:
            if skill in text:
                found.append(skill)
            else:
                missing.append(skill)

        # ✅ Step 3: Match score (based on JD)
        if len(jd_skills) > 0:
            match_score = int((len(found) / len(jd_skills)) * 100)

        # ✅ Step 4: Suggestions
        if match_score == 100:
            suggestions.append("Excellent! Your resume matches the job requirements perfectly.")
        else:
            for skill in missing:
                suggestions.append(f"Consider adding {skill} to your resume")

    return render_template(
        "index.html",
        score=match_score,
        found=found,
        missing=missing,
        suggestions=suggestions
    )

if __name__ == "__main__":
    app.run(debug=True)