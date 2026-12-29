import re

import joblib
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from predictor import DATA_PATH, FEATURES, MODEL_PATH

df = pd.read_csv(DATA_PATH)
df["Type 2"] = df['Type 2'].fillna("None")
df["Mega"] = df["Name"].apply(lambda n : "Mega" in re.findall("[A-Z][a-z]*", n))

encoded = pd.get_dummies(df, columns=["Type 1", "Type 2"])
X, y = encoded[FEATURES], df["Legendary"]

models = {}
for name, classifier in {
    "k-Nearest Neighbours": KNeighborsClassifier(),
    "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42, solver="lbfgs"),
    "Decision Tree CLassifier" : DecisionTreeClassifier(random_state=42)
}.items() :
    models[name] = Pipeline([("scale", StandardScaler()), ("clf", classifier)]).fit(X, y)

joblib.dump(models, MODEL_PATH)
print("Stored in ", MODEL_PATH)