# ATS Resume Checker

A web-based application that analyzes resumes against job descriptions using Python and Flask.

## 🚀 Features
- Upload resume in PDF format
- Paste job description
- Calculates match score based on job requirements
- Identifies missing skills
- Provides suggestions to improve resume
- Clean and simple user interface

## 🧠 How It Works
1. Extracts text from the uploaded PDF resume
2. Identifies relevant skills from the job description
3. Compares resume content with job requirements
4. Calculates a match score
5. Displays missing skills and suggestions

## 🛠️ Tech Stack
- Python
- Flask
- PyPDF2
- HTML
- CSS

## 📂 Project Structure
ats-checker/
├── app.py
├── templates/
│ └── index.html
├── static/
│ └── style.css
├── requirements.txt
└── README.md

## ⚙️ Installation & Run

1. Clone the repository: 

2. Install dependencies:

3. Run the application:

4. Open in browser:

## 📌 Example

### Input
Job Description:
Python SQL Flask Developer

### Output
- Match Score: 66%
- Missing Skills: Flask
- Suggestion: Consider adding flask to your resume

## 🔒 Privacy
This application processes resumes locally and does not store any user data.

## 📈 Future Improvements
- Advanced NLP using spaCy
- Better skill extraction
- Resume keyword highlighting
- Deployment to cloud

## 🙌 Author
Developed as part of learning project in Python, Flask, and AI-based applications.
