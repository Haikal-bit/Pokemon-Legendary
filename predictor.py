from pathlib import Path

import joblib
import pandas as pd

STATS = ["HP", "Attack", "Defense", "Sp. Atk", "Sp. Def", "Speed"]
TYPES = ["Bug", "Dark", "Dragon", "Electric", "Fairy", "Fighting", "Fire", "Flying",
         "Ghost", "Grass", "Ground", "Ice", "Normal", "Poison", "Psychic", "Rock",
         "Steel", "Water"]
TYPES2 = ["None", *TYPES]

MODEL_DIR = Path(__file__).parent / "Part1" / "models"
MODEL_FILES = {"Decision Tree": "decision_tree.joblib",
               "Logistic Regression": "logistic_regression.joblib",
               "K-Nearest Neighbours": "k-nearest_neighbours.joblib"}


def load_models():
    return {name: joblib.load(MODEL_DIR / file) for name, file in MODEL_FILES.items()}


def validate(raw):
    data, errors = {}, []

    type1, type2 = raw.get("Type 1"), raw.get("Type 2")
    if type1 not in TYPES:
        errors.append("Choose a valid Type 1")
    if type2 not in TYPES2:
        errors.append("Choose a valid Type 2 (or None)")
    if type1 is not None and type1 == type2:
        errors.append("Type 2 cannot be the same as Type 1")
    data["Type 1"], data["Type 2"] = type1, type2

    for name, low, high in [*((s, 1, 255) for s in STATS), ("Generation", 1, 6)]:
        value = str(raw.get(name) or "").strip()
        if not value:
            errors.append(f"{name} must be filled in")
            continue
        try:
            number = float(value)
        except ValueError:
            errors.append(f"{name} must be a number, not '{value}'")
            continue
        if not number.is_integer() or not low <= number <= high:
            errors.append(f"{name} must be a whole number from {low} to {high}")
            continue
        data[name] = int(number)

    if not errors:
        data["Total"] = sum(data[s] for s in STATS)
    data["Mega"] = int(bool(raw.get("Mega")))
    return data, errors


def predict(model, data):
    """Return (is_legendary, legendary_probability)."""
    row = pd.DataFrame([data])
    return bool(model.predict(row)[0]), float(model.predict_proba(row)[0][1])
