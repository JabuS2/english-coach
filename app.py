import os
from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from prompts import get_teacher_prompt
from openai import OpenAI
import httpx
import json

app = Flask(__name__)
app.secret_key = os.urandom(24)  # In production, use a stable secret key

# Create a custom httpx client to avoid proxies issue with Python 3.14
http_client = httpx.Client(
    follow_redirects=True,
)

# Initialize OpenRouter client with custom http client
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    http_client=http_client,
)

# Level classification thresholds
LEVEL_THRESHOLDS = {
    "basico": (0, 3),
    "intermediario": (4, 7),
    "avancado": (8, 10),
}

def get_level_from_score(score: int) -> str:
    if score <= 3:
        return "Básico"
    elif score <= 7:
        return "Intermediário"
    else:
        return "Avançado"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/landing")
def landing():
    return render_template("landing.html")

@app.route("/test")
def test():
    return render_template("test.html")

@app.route("/test/submit", methods=["POST"])
def submit_test():
    data = request.get_json()
    score = data.get("score", 0)
    level = get_level_from_score(score)
    session["score"] = score
    session["level"] = level
    # Initialize conversation history
    session["conversation_history"] = []
    return jsonify({"redirect": url_for("result")})

@app.route("/result")
def result():
    score = session.get("score", 0)
    level = session.get("level", "Básico")
    return render_template("result.html", score=score, level=level)

@app.route("/chat")
def chat():
    # Ensure level is set
    if "level" not in session:
        return redirect(url_for("index"))
    return render_template("chat.html", level=session["level"])

@app.route("/chat/message", methods=["POST"])
def chat_message():
    if "level" not in session:
        return jsonify({"error": "Session expired"}), 400

    user_message = request.get_json().get("message", "")
    if not user_message:
        return jsonify({"error": "Empty message"}), 400

    # Get conversation history from session
    history = session.get("conversation_history", [])

    # Build the prompt for the AI
    system_prompt = get_teacher_prompt(session["level"], history)

    # Prepare messages for the API
    messages = [
        {"role": "system", "content": system_prompt},
    ]
    # Add conversation history
    for msg in history:
        messages.append({"role": msg["role"], "content": msg["content"]})
    # Add current user message
    messages.append({"role": "user", "content": user_message})

    try:
        # Call the OpenRouter API
        completion = client.chat.completions.create(
            model="anthropic/claude-3-haiku",  # Using Haiku for cost-effectiveness; can be changed
            messages=messages,
            max_tokens=500,
            temperature=0.7,
        )
        ai_response = completion.choices[0].message.content
    except Exception as e:
        ai_response = "Desculpe, ocorreu um erro ao processar sua mensagem. Por favor, tente novamente."
        # In production, log the error

    # Parse the AI response: expected format "English response with **corrections**|||Explanation in Portuguese"
    # We'll split by '|||'
    parts = ai_response.split('|||', 1)
    if len(parts) == 2:
        english_part = parts[0].strip()
        portuguese_part = parts[1].strip()
    else:
        # If the format is not as expected, treat the whole response as English and no explanation
        english_part = ai_response
        portuguese_part = ""

    # Update conversation history
    # We store the original AI response (with markers) for now, but we could store the parsed parts.
    history.append({"role": "user", "content": user_message})
    history.append({"role": "assistant", "content": ai_response})  # Store raw for simplicity
    session["conversation_history"] = history

    return jsonify({
        "response": ai_response,
        "english_part": english_part,
        "portuguese_part": portuguese_part
    })

if __name__ == "__main__":
    app.run(debug=True)