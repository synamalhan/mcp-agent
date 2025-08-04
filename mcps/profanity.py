from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/check", methods=["POST"])
def check_profanity():
    text = request.json.get("text", "").lower()
    has_profanity = any(word in text for word in ["badword", "hate", "stupid"])
    return jsonify({"profanity": has_profanity})

if __name__ == "__main__":
    app.run(port=5001)
