import math
from pathlib import Path
import joblib
import pandas as pd

STATS = ["HP", "Attack", "Defense", "Sp. Atk", "Sp. Def", "Speed"]
TYPES = ["Bug", "Dark", "Dragon", "Electric", "Fairy", "Fighting", "Fire", "Flying",
         "Ghost", "Grass", "Ground", "Ice", "Normal", "Poison", "Psychic", "Rock",
         "Steel", "Water"]
TYPES2 = TYPES.copy()
TYPES2.insert(TYPES2.index("Ice") + 1, "None")

FEATURES = ["Total", *STATS, "Generation", "Mega"
            , *(f"Type 1_{t}" for t in TYPES), *(f"Type 2_{t}" for t in TYPES2) ]

DATA_PATH = Path(__file__).with_name("Pokemon.csv")
MAX_MISSING = 2
MODEL_PATH = Path(__file__).with_name("models.joblib")

def load_models(path=MODEL_PATH):

    if not Path(path).exists() :
        raise FileNotFoundError("Joblid models files not found !")
    models = joblib.load(path)
    if not isinstance(models, dict) or not models :
        raise ValueError("Models is not dict.")

    return models

def validate(raw) :
    data, error= {},[]

    type1 = raw.get("Type 1")
    type2 = raw.get("Type 2")
    if type1 not in TYPES : error.append("Choose Valid Type 1")
    if type2 not in TYPES2 : error.append("Choose Valid Type 2")
    if type1 == type2 : error.append("Type 1 Cannot Same With Type 2")

    data["Type 1"], data["Type 2"] = type1, type2

    for name, low, high in [*((s, 1, 255) for s in STATS), ("Generation", 1, 6)] : 
        value = str(raw.get(name) if raw.get(name) is not None else "").strip()

        if value == "" :
            error.append(f"{name} Must Be Filled !")

        try :
            number = float(value)
        except ValueError :
            error.append(f"{name} Must Number. Not {value}")
            continue

        if not number.is_integer() or not low <= number <= high :
            error.append(f"{name} Must Integer between {low} and {high}")
            continue

        data[name] = int(number)

    data["Total"] = sum(data[s] for s in STATS)
    data["Mega"] = bool(raw.get("Mega"))

    return data, error

def arrange_dataset(data, columns) :

    encoded = {k : v for k, v in data.items() if k not in ("Type1", "Type2")}

    for slot in ("Type 1", "Type 2") : 
        if slot == "Type 1" :
            for t in TYPES :
                encoded[f"{slot}_{t}"] = int(data[slot] == t)
        elif slot == "Type 2" :
                for t in TYPES2 :
                    encoded[f"{slot}_{t}"] = int(data[slot] == t)

    unknown = [c for c in columns if c not in encoded]
    if unknown :
        raise ValueError (f"{unknown} Dont Have in the column")

    return pd.DataFrame([[encoded[c] for c in columns]], columns=list(columns))

def predict(model, data) :
    row = arrange_dataset(data, getattr(model, "features_name_in_", FEATURES))
    label = model.predict(row)[0]

    return bool(label)