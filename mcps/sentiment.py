from flask import Flask, request, jsonify
from transformers import pipeline

app = Flask(__name__)
sentiment_analyzer = pipeline("sentiment-analysis")

@app.route("/analyze", methods=["POST"])
def analyze():
    text = request.json.get("text", "")
    result = sentiment_analyzer(text)[0]  # e.g., {'label': 'POSITIVE', 'score': 0.99}
    return jsonify({"sentiment": result["label"], "confidence": round(result["score"], 3)})

if __name__ == "__main__":
    app.run(port=5002)
