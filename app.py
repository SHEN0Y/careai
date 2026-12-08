from flask import Flask, render_template, request, jsonify
from model import predict_conditions, SYMPTOMS, CONDITIONS
from datetime import datetime

app = Flask(__name__)

@app.get("/")
def home():
    return render_template("index.html", symptoms=SYMPTOMS, condition_count=len(CONDITIONS))

@app.post("/api/predict")
def predict():
    payload = request.get_json(silent=True) or {}
    selected = payload.get("symptoms", [])
    if not isinstance(selected, list):
        return jsonify({"error": "Symptoms must be a list."}), 400
    selected = [s for s in selected if s in SYMPTOMS]
    if len(selected) < 2:
        return jsonify({"error": "Please select at least two symptoms for this demonstration."}), 400
    results = predict_conditions(selected)
    return jsonify({
        "results": results,
        "selected": selected,
        "generated_at": datetime.now().strftime("%d %b %Y, %I:%M %p"),
        "notice": "Educational demonstration only. This is not a diagnosis or a clinically validated risk estimate."
    })

@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "model": "Random Forest demo classifier", "conditions": len(CONDITIONS)})

if __name__ == "__main__":
    app.run(debug=True)
