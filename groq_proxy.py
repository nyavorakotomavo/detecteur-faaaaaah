from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"

@app.route("/v1/chat/completions", methods=["POST"])
def chat():
    data = request.get_json()

    data["model"] = "openai/gpt-oss-20b"

    headers = {
        "Authorization": "Bearer " + os.environ["OPENAI_API_KEY"],
        "Content-Type": "application/json"
    }

    r = requests.post(
        GROQ_URL,
        json=data,
        headers=headers
    )

    return jsonify(r.json()), r.status_code

@app.route("/v1/models", methods=["GET"])
def models():
    return jsonify({
        "object": "list",
        "data": [{
            "id": "gpt-3.5-turbo",
            "object": "model",
            "owned_by": "groq"
        }]
    })

app.run(host="127.0.0.1", port=8000)