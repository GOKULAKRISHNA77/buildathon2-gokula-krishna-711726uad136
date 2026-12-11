from flask import Flask, render_template, request

app = Flask(__name__)

# Quiz Questions List (In Proper English)
QUESTIONS = [
    {
        "id": 1,
        "question": "Which built-in function is used to find the length of a list in Python?",
        "options": ["count()", "len()", "size()", "length()"],
        "answer": "len()"
    },
    {
        "id": 2,
        "question": "Flask is a micro web framework written in which programming language?",
        "options": ["Java", "JavaScript", "Python", "C++"],
        "answer": "Python"
    },
    {
        "id": 3,
        "question": "In which folder does Flask look for HTML files by default?",
        "options": ["static", "views", "pages", "templates"],
        "answer": "templates"
    },
    {
        "id": 4,
        "question": "What is the output of 10 // 3 in Python?",
        "options": ["3.33", "3", "1", "4"],
        "answer": "3"
    },
    {
        "id": 5,
        "question": "Which HTTP method is used to securely submit form data to a server?",
        "options": ["GET", "POST", "SEND", "PUSH"],
        "answer": "POST"
    }
]

@app.route("/", methods=["GET", "POST"])
def quiz():
    score = None
    total = len(QUESTIONS)
    results = []

    if request.method == "POST":
        score = 0
        for q in QUESTIONS:
            user_ans = request.form.get(f"q_{q['id']}")
            is_correct = (user_ans == q["answer"])
            if is_correct:
                score += 1
            results.append({
                "question": q["question"],
                "user_ans": user_ans or "Not Answered",
                "correct_ans": q["answer"],
                "is_correct": is_correct
            })

    return render_template("index.html", questions=QUESTIONS, score=score, total=total, results=results)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
