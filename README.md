# CareAI — AI Disease Prediction & Healthcare Pattern Explorer

A software-only BTech CSE project demonstrating a symptom-based machine-learning workflow using Flask, scikit-learn, HTML, CSS and JavaScript.

## Important safety and academic note

This is an **educational prototype only**. The classifier is trained on synthetic, hand-authored symptom patterns generated in `model.py`. It is not trained or validated on real patient records, and its output is not a diagnosis, clinical risk estimate, treatment recommendation, or triage tool. Do not use it to make healthcare decisions.

For a research-grade version, replace the synthetic data with a properly licensed, clinically reviewed dataset; document its provenance and limitations; evaluate it with an appropriate held-out external dataset; and obtain clinical oversight.

## Features

- Responsive medical dashboard UI
- Searchable symptom selection with category filters
- Flask REST endpoint for predictions
- Random Forest classifier with 20 illustrative condition labels
- Top-five pattern ranking
- Clear educational-use disclaimer
- No account, database, or external API required

## Run locally

1. Install Python 3.10 or newer.
2. Extract this project ZIP and open a terminal in the project folder.
3. Create and activate a virtual environment:

   **Windows**
   ```bash
   py -m venv .venv
   .venv\Scripts\activate
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Start the app:
   ```bash
   python app.py
   ```
6. Open http://127.0.0.1:5000 in your browser.

## Project structure

```text
ai_healthcare_disease_prediction/
├── app.py
├── model.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── app.js
    └── style.css
```

## API

`POST /api/predict`

Example JSON:
```json
{
  "symptoms": ["fever", "cough", "fatigue"]
}
```

`GET /api/health` returns basic app/model status.

## Suggested improvements for a final-year submission

1. Source a suitable, licensed and documented dataset.
2. Consult a qualified healthcare professional to review symptom mappings and intended use.
3. Compare Logistic Regression, Random Forest and XGBoost using a leakage-safe split.
4. Report macro-F1, per-class precision/recall, confusion matrix and calibration; avoid presenting accuracy alone.
5. Add explainability (e.g. feature importance or SHAP) with careful interpretation.
6. Add user authentication and encrypted storage only if there is a genuine need to store sensitive data.
7. Keep emergency symptom guidance separate from the classifier and have it reviewed by a clinician.

## Academic presentation outline

- Problem statement and motivation
- Existing limitations of symptom-checking systems
- Proposed architecture
- Dataset provenance and preprocessing
- Model selection and evaluation
- UI and API demonstration
- Limitations, privacy and responsible-use safeguards
- Future scope
