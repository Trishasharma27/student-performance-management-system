from flask import Flask, render_template, request, redirect
import json

app = Flask(__name__)
FILE_NAME = "students.json"

def load_data():
    try:
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    except:
        return {}

def save_data(data):
    with open(FILE_NAME, "w") as f:
        json.dump(data, f, indent=4)

@app.route("/")
def index():
    students = load_data()
    return render_template("index.html", students=students)

@app.route("/add", methods=["POST"])
def add_student():
    roll = request.form["roll"]
    name = request.form["name"]

    english = int(request.form["english"])
    maths = int(request.form["maths"])
    science = int(request.form["science"])
    computer = int(request.form["computer"])

    total = english + maths + science + computer
    percentage = round(total / 4, 2)

    # Grade logic
    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    else:
        grade = "Fail"

    students = load_data()
    students[roll] = {
        "name": name,
        "english": english,
        "maths": maths,
        "science": science,
        "computer": computer,
        "percentage": percentage,
        "grade": grade
    }

    save_data(students)
    return redirect("/")

@app.route("/delete/<roll>")
def delete_student(roll):
    students = load_data()
    if roll in students:
        del students[roll]
        save_data(students)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
