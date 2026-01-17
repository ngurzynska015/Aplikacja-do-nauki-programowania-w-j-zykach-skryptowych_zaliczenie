
from flask import Flask, jsonify, send_file

app = Flask(__name__)

# Zadania wpisane "na sztywno" – najprostsze rozwiązanie
TASKS = [
    {
        "id": "py1",
        "language": "python",
        "question": "Jaki będzie wynik kodu: print(2 + 3)?",
        "answers": ["4", "5", "23"],
        "correct": "5"
    },
    {
        "id": "py2",
        "language": "python",
        "question": "Jakim znakiem zaczyna się komentarz w Pythonie?",
        "answers": ["//", "#", "/*"],
        "correct": "#"
    },
    {
        "id": "js1",
        "language": "javascript",
        "question": "Jak wyświetlić tekst w konsoli JavaScript?",
        "answers": ["print()", "console.log()", "echo"],
        "correct": "console.log()"
    },
    {
        "id": "js2",
        "language": "javascript",
        "question": "Jaki będzie wynik: 3 == '3' ?",
        "answers": ["true", "false"],
        "correct": "true"
    }
]

@app.route("/")
def index():
    return send_file("index.html")

@app.route("/api/tasks")
def get_tasks():
    return jsonify(TASKS)

if __name__ == "__main__":
    app.run(debug=True)

