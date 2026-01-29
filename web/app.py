import os
import sys
from flask import Flask, render_template, request, jsonify

sys.path.append(os.path.abspath(".."))

from src.predict import SpamPredictor

app = Flask(__name__, template_folder="templates")

MODELS_PATH = os.path.join(os.path.dirname(__file__), "..", "models")

try:
    predictor = SpamPredictor(MODELS_PATH)
    metrics = predictor.metrics
except Exception as e:
    print("Model loading failed:", e)
    predictor = None
    metrics = {}

@app.route("/")
def index():
    return render_template(
        "index.html",
        accuracy=metrics.get("accuracy"),
        precision=metrics.get("precision"),
        recall=metrics.get("recall"),
        f1_score=metrics.get("f1_score")
    )

@app.route("/predict", methods=["POST"])
def predict():
    if predictor is None:
        return jsonify({"error": "Model not loaded"}), 500

    data = request.get_json()
    message = data.get("message", "").strip()

    if not message:
        return jsonify({"error": "Empty message"}), 400

    return jsonify(predictor.predict(message))

@app.route("/health")
def health():
    return jsonify({
        "status": "ok" if predictor else "error",
        "model_loaded": predictor is not None
    })

if __name__ == "__main__":
    app.run(debug=True)
