from flask import Flask, request, jsonify
from transformers import pipeline

app = Flask(__name__)
toxicity_model = pipeline("text-classification", model="unitary/toxic-bert", top_k=None)

@app.route("/evaluate", methods=["POST"])
def evaluate():
    text = request.json.get("text", "")
    preds = toxicity_model(text)[0]  # List of labels with scores
    scores = {label["label"]: round(label["score"], 3) for label in preds}
    return jsonify(scores)

if __name__ == "__main__":
    app.run(port=5003)
