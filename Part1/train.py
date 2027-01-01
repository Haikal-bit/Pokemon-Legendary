"""Train, tune, evaluate and save the three models.  Run: python train.py"""
import json
from importlib.metadata import version
from pathlib import Path

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, precision_score, recall_score
from sklearn.model_selection import GridSearchCV, StratifiedGroupKFold
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

HERE = Path(__file__).parent
OUT = HERE / "models"
NUMERIC = ["Total", "HP", "Attack", "Defense", "Sp. Atk", "Sp. Def", "Speed", "Generation", "Mega"]
CATEGORICAL = ["Type 1", "Type 2"]
SEED = 42

# 1. Data
df = pd.read_csv(HERE / "Pokemon.csv")
df["Type 2"] = df["Type 2"].fillna("None")
df["Mega"] = df["Name"].str.contains("Mega ").astype(int)  # the space skips "Meganium"
X, y, groups = df[NUMERIC + CATEGORICAL], df["Legendary"].astype(int), df["#"]

# 2. Hold out about 20%; forms sharing a Pokedex number stay on one side
train, test = next(StratifiedGroupKFold(5, shuffle=True, random_state=SEED).split(X, y, groups))

# 3. Models and the settings to try
MODELS = {
    "Logistic Regression": (
        LogisticRegression(max_iter=5000, random_state=SEED),
        {"model__C": [0.1, 1, 10], "model__class_weight": [None, "balanced"]},
    ),
    "Decision Tree": (
        DecisionTreeClassifier(random_state=SEED),
        {"model__max_depth": [3, 5, 8, None], "model__min_samples_leaf": [1, 3, 5],
         "model__class_weight": [None, "balanced"]},
    ),
    "K-Nearest Neighbours": (
        KNeighborsClassifier(),
        {"model__n_neighbors": [3, 5, 7, 9, 11], "model__weights": ["uniform", "distance"]},
    ),
}

OUT.mkdir(exist_ok=True)
results = {}
for name, (model, grid) in MODELS.items():
    prep = ColumnTransformer([
        ("num", StandardScaler(), NUMERIC),
        ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL),
    ])
    search = GridSearchCV(
        Pipeline([("prep", prep), ("model", model)]), grid, scoring="f1",
        cv=StratifiedGroupKFold(5, shuffle=True, random_state=SEED),
    )
    search.fit(X.iloc[train], y.iloc[train], groups=groups.iloc[train])  # training data only
    pred = search.predict(X.iloc[test])
    truth = y.iloc[test]
    results[name] = {
        "accuracy": accuracy_score(truth, pred),
        "precision": precision_score(truth, pred, zero_division=0),
        "recall": recall_score(truth, pred),
        "f1": f1_score(truth, pred),
        "cv_f1": search.best_score_,
        "confusion_matrix": confusion_matrix(truth, pred).tolist(),
        "best_params": search.best_params_,
    }
    joblib.dump(search.best_estimator_, OUT / f"{name.lower().replace(' ', '_')}.joblib")
    print(f"{name}: test F1 {results[name]['f1']:.3f}, CV F1 {search.best_score_:.3f}")

# 4. Save what the UI needs
info = {
    "features": NUMERIC + CATEGORICAL,
    "rows": len(df), "legendary": int(y.sum()),
    "train_rows": len(train), "test_rows": len(test),
    "results": results,
}
(OUT / "metrics.json").write_text(json.dumps(info, indent=2))
packages = ["pandas", "scikit-learn", "joblib", "streamlit"]
(HERE / "requirements.txt").write_text("".join(f"{p}=={version(p)}\n" for p in packages))
