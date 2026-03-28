from flask import Flask, render_template, request, jsonify
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

# 🌱 Buzzwords list
buzzwords = ["eco-friendly", "green", "natural", "sustainable", "organic"]

# 🌍 Function to extract text from URL
def extract_text_from_url(url):
    try:
        response = requests.get(url, timeout=5)
        soup = BeautifulSoup(response.text, "html.parser")

        # Remove script & style (cleaner text)
        for script in soup(["script", "style"]):
            script.extract()

        text = soup.get_text(separator=" ")
        return text
    except:
        return ""

# 🏠 Home route
@app.route("/")
def home():
    return render_template("index.html")

# 🔍 Analyze route
@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.json
    text = data.get("text", "")

    # 🌍 If URL is given → extract text
    if text.startswith("http"):
        text = extract_text_from_url(text)

    text = text.lower()

    # 🔍 Detect buzzwords
    detected = [word for word in buzzwords if word in text]

    # 🎯 Trust Score Logic
    score = 100 - (len(detected) * 20)

    if score < 0:
        score = 0

    # 🧠 Analysis
    if detected:
        analysis = "❌ Marketing Fluff: Uses vague buzzwords without proof."
    else:
        analysis = "✅ Seems more evidence-based."

    # 📤 Send response
    return jsonify({
        "buzzwords": detected,
        "analysis": analysis,
        "score": score
    })

# ▶️ Run app
if __name__ == "__main__":
    app.run(debug=True)