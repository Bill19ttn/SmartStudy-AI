from flask import Flask, jsonify, request
from flask_cors import CORS
import json
from ai_engine import analyze_answers

app = Flask(__name__)
CORS(app)

with open("questions.json", "r") as f:
    QUESTIONS = json.load(f)

@app.route("/quiz", methods=["GET"])
def get_quiz():
    quiz = []
    for q in QUESTIONS:
        quiz.append({
            "id": q["id"],
            "question": q["question"],
            "choices": q["choices"],
            "topic": q["topic"]
        })
    return jsonify(quiz)

@app.route("/submit", methods=["POST"])
def submit_quiz():
    data = request.json
    user_answers = data["answers"]
    detailed_answers = []

    for ans in user_answers:
        question = next(q for q in QUESTIONS if q["id"] == ans["id"])
        is_correct = ans["choice"] == question["answer"]

        detailed_answers.append({
            "topic": question["topic"],
            "correct": is_correct
        })

    result = analyze_answers(detailed_answers)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)