"""Model Performance Dashboard.  Run: streamlit run dashboard.py"""
import json
from pathlib import Path

import pandas as pd
import streamlit as st

HERE = Path(__file__).parent


def render():
    st.title("Model performance")
    path = HERE / "models" / "metrics.json"
    if not path.exists():
        st.error("No saved results. Run `python train.py` first.")
        return
    info = json.loads(path.read_text())
    results = info["results"]

    st.subheader("Dataset")
    a, b, c, d = st.columns(4)
    a.metric("Pokémon", info["rows"])
    b.metric("Legendary", f"{info['legendary']} ({info['legendary'] / info['rows']:.1%})")
    c.metric("Training rows", info["train_rows"])
    d.metric("Test rows", info["test_rows"])

    st.subheader("Overview")
    keys = {"accuracy": "Accuracy", "precision": "Precision", "recall": "Recall",
            "f1": "F1-score", "cv_f1": "Cross-validation F1"}
    table = pd.DataFrame(
        {label: {m: r[k] for m, r in results.items()} for k, label in keys.items()}
    )
    st.dataframe(table.style.format("{:.1%}"))

    st.subheader("One model in detail")
    name = st.selectbox("Model", list(results))
    r = results[name]
    for col, (k, label) in zip(st.columns(4), list(keys.items())[:4]):
        col.metric(label, f"{r[k]:.1%}")
    st.write("Confusion matrix on the test set")
    st.table(pd.DataFrame(
        r["confusion_matrix"],
        index=["Actual: not Legendary", "Actual: Legendary"],
        columns=["Predicted: not Legendary", "Predicted: Legendary"],
    ))
    st.caption("Legendary Pokémon are rare, so judge the models by F1-score, not accuracy alone.")


if __name__ == "__main__":
    render()
