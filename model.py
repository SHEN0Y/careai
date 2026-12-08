"""
Educational symptom-pattern classifier.

IMPORTANT:
This is a classroom prototype trained on synthetic, hand-authored symptom
patterns. It is not trained or validated on patient records and must not be
used for diagnosis, treatment, triage, or medical decisions.
"""
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import LabelEncoder

SYMPTOMS = [
    "fever", "cough", "sore_throat", "runny_nose", "headache",
    "fatigue", "body_ache", "nausea", "vomiting", "diarrhea",
    "abdominal_pain", "chest_pain", "shortness_of_breath", " dizziness",
    "joint_pain", "rash", "itching", "frequent_urination", "increased_thirst",
    "blurred_vision", "weight_loss", "back_pain", "burning_urination",
    "sneezing", "loss_of_smell", "chills", "muscle_weakness", "swelling"
]
# Remove accidental leading whitespace from display/model key.
SYMPTOMS = [s.strip() for s in SYMPTOMS]

CONDITION_PROFILES = {
    "Common cold": ["runny_nose", "sneezing", "sore_throat", "cough", "headache"],
    "Influenza-like illness": ["fever", "chills", "body_ache", "fatigue", "headache", "cough"],
    "Viral gastroenteritis": ["nausea", "vomiting", "diarrhea", "abdominal_pain", "fever"],
    "Migraine": ["headache", "nausea", "vomiting", "blurred_vision", "fatigue"],
    "Allergic rhinitis": ["sneezing", "runny_nose", "itching", "headache"],
    "Asthma-like respiratory symptoms": ["cough", "shortness_of_breath", "chest_pain"],
    "Acid reflux-like symptoms": ["chest_pain", "nausea", "sore_throat"],
    "Urinary tract infection": ["frequent_urination", "burning_urination", "abdominal_pain", "fever"],
    "Type 2 diabetes risk pattern": ["increased_thirst", "frequent_urination", "blurred_vision", "fatigue", "weight_loss"],
    "Iron-deficiency anaemia pattern": ["fatigue", "dizziness", "shortness_of_breath", "muscle_weakness", "headache"],
    "Tension headache": ["headache", "neck_pain", "fatigue"],
    "Dermatitis-like skin irritation": ["rash", "itching", "swelling"],
    "Food intolerance pattern": ["abdominal_pain", "bloating", "diarrhea", "nausea"],
    "Musculoskeletal strain": ["back_pain", "joint_pain", "muscle_weakness", "swelling"],
    "Sinusitis-like symptoms": ["headache", "runny_nose", "sore_throat", "loss_of_smell", "fever"],
    "Bronchitis-like symptoms": ["cough", "fatigue", "chest_pain", "shortness_of_breath"],
    "Chickenpox-like rash pattern": ["fever", "rash", "itching", "fatigue"],
    "Dehydration pattern": ["dizziness", "fatigue", "headache", "nausea", "muscle_weakness"],
    "Kidney stone-like symptoms": ["back_pain", "nausea", "vomiting", "abdominal_pain", "burning_urination"],
    "Thyroid dysfunction screening pattern": ["fatigue", "weight_loss", "joint_pain", "muscle_weakness", "swelling"]
}
# Add a few harmless supporting features so the interface has a broad symptom list.
# Profiles are deliberately simplified teaching examples, not clinical definitions.

CONDITIONS = list(CONDITION_PROFILES.keys())
rng = np.random.default_rng(42)

def _make_training_data(samples_per_condition=180):
    X, y = [], []
    for label, profile in CONDITION_PROFILES.items():
        for _ in range(samples_per_condition):
            row = np.zeros(len(SYMPTOMS), dtype=int)
            for symptom in profile:
                if symptom in SYMPTOMS:
                    idx = SYMPTOMS.index(symptom)
                    row[idx] = int(rng.random() < 0.82)
            # Random noise represents overlapping symptoms in this toy dataset.
            for i in range(len(SYMPTOMS)):
                if row[i] == 0 and rng.random() < 0.035:
                    row[i] = 1
            # Avoid empty rows.
            if not row.any():
                row[SYMPTOMS.index(profile[0])] = 1
            X.append(row)
            y.append(label)
    return np.asarray(X), np.asarray(y)

_X, _y = _make_training_data()
_encoder = LabelEncoder()
_y_encoded = _encoder.fit_transform(_y)
_X_train, _X_test, _y_train, _y_test = train_test_split(
    _X, _y_encoded, test_size=0.2, random_state=42, stratify=_y_encoded
)
_model = RandomForestClassifier(n_estimators=220, max_depth=12, random_state=42, class_weight="balanced")
_model.fit(_X_train, _y_train)
MODEL_DEMO_ACCURACY = accuracy_score(_y_test, _model.predict(_X_test))

def predict_conditions(selected_symptoms):
    vector = np.zeros((1, len(SYMPTOMS)), dtype=int)
    for symptom in selected_symptoms:
        if symptom in SYMPTOMS:
            vector[0, SYMPTOMS.index(symptom)] = 1
    probs = _model.predict_proba(vector)[0]
    ranked = sorted(zip(_encoder.classes_, probs), key=lambda x: x[1], reverse=True)[:5]
    # These are model scores from synthetic data, not clinical probabilities.
    return [
        {"condition": name, "score": round(float(score) * 100, 1),
         "explanation": "Pattern similarity within the educational demo dataset."}
        for name, score in ranked
    ]
