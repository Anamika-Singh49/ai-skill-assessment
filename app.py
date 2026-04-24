from flask import Flask, render_template, request

app = Flask(__name__)

def analyze(jd, resume):
    # 🎯 Real skill keywords list
    skills = [
        "python","java","c++","sql","excel","machine learning",
        "data analysis","html","css","javascript","react","node",
        "git","github","aws","power bi","tableau","numpy","pandas"
    ]

    jd_text = jd.lower()
    resume_text = resume.lower()

    # ✅ matched & missing skills
    matched = [skill for skill in skills if skill in jd_text and skill in resume_text]
    missing = [skill for skill in skills if skill in jd_text and skill not in resume_text]

    # ✅ skill level logic
    total = len(matched) + len(missing)

    if total == 0:
        level = "No Data"
    else:
        percent = (len(matched) / total) * 100
        if percent > 70:
            level = "Advanced"
        elif percent > 40:
            level = "Intermediate"
        else:
            level = "Beginner"

    # ✅ final result
    result = f"""
Matched Skills:
{', '.join(matched) if matched else "None"}

Missing Skills:
{', '.join(missing) if missing else "None"}

Skill Level:
{level}

Learning Plan:
- Learn missing skills
- Build real projects
- Practice coding daily
- Revise fundamentals
"""
    return result


@app.route("/", methods=["GET", "POST"])
def index():
    result = ""

    if request.method == "POST":
        jd = request.form.get("jd", "")
        resume = request.form.get("resume", "")

        file = request.files.get("resume_file")
        if file and file.filename != "":
            try:
                resume = file.read().decode("utf-8")
            except:
                resume = "File read error"

        result = analyze(jd, resume)

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)