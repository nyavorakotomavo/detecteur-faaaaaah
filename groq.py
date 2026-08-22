from flask import Flask, request, Response
import requests, os
app = Flask(__name__)
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
@app.route("/v1/chat/completions", methods=["POST"])
def chat():
    data = request.get_json(force=True)
    # Remplacement par un modele valide sur l'API Groq
    data["model"] = "llama-3.3-70b-versatile"
    key = os.environ.get("GROQ_API_KEY") or os.environ.get("OPENAI_API_KEY")
    if not key:
        return Response('{"error":{"message":"API Key missing in environment"}}', status=500, mimetype="application/json")
    try:
        headers = {
            "Authorization": "Bearer " + key,
            "Content-Type": "application/json"
        }
        r = requests.post(GROQ_URL, json=data, headers=headers, timeout=300)
        print("Groq Status:", r.status_code)
        if r.status_code != 200:
            print("Groq Error Response:", r.text)
        return Response(r.content, status=r.status_code, mimetype="application/json")
    except Exception as e:
        print("Proxy error:", repr(e))
        return Response('{"error":{"message":"Proxy internal error"}}', status=500, mimetype="application/json")
@app.route("/v1/models")
def models():
    return {"object":"list","data":[{"id":"gpt-3.5-turbo","object":"model","owned_by":"groq"}]}
app.run(host="127.0.0.1", port=8000)
