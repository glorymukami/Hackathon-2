from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector
import requests
import os

app = Flask(__name__)
CORS(app)  # allow frontend requests

# MySQL Config
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="yourpassword",
    database="flashcards_db"
)
cursor = db.cursor()

# Hugging Face API Config
HF_API_URL = "https://api-inference.huggingface.co/models/deepset/roberta-base-squad2"
HF_API_KEY = os.getenv("HF_API_KEY")  # set your Hugging Face API key in environment

headers = {"Authorization": f"Bearer {HF_API_KEY}"}

@app.route("/generate", methods=["POST"])
def generate_flashcards():
    data = request.json
    study_notes = data.get("notes", "")

    # For now, simulate with dummy questions
    # TODO: Replace with real Hugging Face inference
    questions = [
        {"q": f"What is the key point of: {study_notes[:30]}...?", "a": "Generated Answer"}
        for _ in range(5)
    ]

    # Save to DB
    for qa in questions:
        cursor.execute("INSERT INTO flashcards (question, answer) VALUES (%s, %s)", (qa["q"], qa["a"]))
    db.commit()

    return jsonify(questions)

@app.route("/flashcards", methods=["GET"])
def get_flashcards():
    cursor.execute("SELECT id, question, answer FROM flashcards")
    rows = cursor.fetchall()
    flashcards = [{"id": r[0], "q": r[1], "a": r[2]} for r in rows]
    return jsonify(flashcards)

if __name__ == "__main__":
    app.run(debug=True)
