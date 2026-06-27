from flask import Flask, render_template, request
import pdfplumber

app = Flask(__name__)

skills_db = [
    "python", "java", "c", "c++",
    "html", "css", "javascript",
    "sql", "mysql", "machine learning"
]

def extract_text(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text.lower()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    file = request.files['resume']

    path = "uploads/" + file.filename
    file.save(path)

    text = extract_text(path)

    found_skills = []

    for skill in skills_db:
        if skill in text:
            found_skills.append(skill)

    return render_template('index.html', skills=found_skills)

if __name__ == "__main__":
    app.run(debug=True)