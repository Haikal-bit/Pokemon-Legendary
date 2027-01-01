"""Run: python -m streamlit run main.py"""
import runpy
from pathlib import Path

import streamlit as st

from Part1.dashboard import render as model_performance

runpy.run_path(str(Path(__file__).with_name("app.py")))  # Predictor (top)
st.divider()
model_performance()  # analysis dashboard (bottom)