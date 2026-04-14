from flask import Flask, render_template, request, jsonify
import json, os

app = Flask(__name__)
DATA_FILE = "students.json"

def load_students():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE) as f:
            return json.load(f)
    return []

def save_students(students):
    with open(DATA_FILE, "w") as f:
        json.dump(students, f)

def get_grade(avg):
    if avg >= 90: return "A", "Outstanding"
    if avg >= 80: return "B", "Excellent"
    if avg >= 70: return "C", "Good"
    if avg >= 60: return "D", "Average"
    return "F", "Needs Improvement"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/students", methods=["GET"])
def get_students():
    return jsonify(load_students())

@app.route("/api/students", methods=["POST"])
def add_student():
    data = request.json
    name = data.get("name", "").strip()
    marks = data.get("marks", [])

    if not name:
        return jsonify({"error": "Name is required"}), 400
    if not marks or not all(isinstance(m, (int, float)) and 0 <= m <= 100 for m in marks):
        return jsonify({"error": "Marks must be numbers between 0 and 100"}), 400

    avg = round(sum(marks) / len(marks), 2)
    grade, status = get_grade(avg)

    students = load_students()
    student = {
        "id": len(students) + 1,
        "name": name,
        "marks": marks,
        "average": avg,
        "grade": grade,
        "status": status
    }
    students.append(student)
    save_students(students)
    return jsonify(student), 201

@app.route("/api/students/<int:sid>", methods=["DELETE"])
def delete_student(sid):
    students = load_students()
    students = [s for s in students if s["id"] != sid]
    save_students(students)
    return jsonify({"message": "Deleted"})

@app.route("/api/stats", methods=["GET"])
def stats():
    students = load_students()
    if not students:
        return jsonify({"total": 0, "avg": 0, "top": None, "pass_rate": 0})
    averages = [s["average"] for s in students]
    top = max(students, key=lambda s: s["average"])
    passed = sum(1 for s in students if s["grade"] != "F")
    return jsonify({
        "total": len(students),
        "avg": round(sum(averages) / len(averages), 2),
        "top": top["name"],
        "pass_rate": round((passed / len(students)) * 100, 1)
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
