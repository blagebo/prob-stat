import pandas as pd
import numpy as np
import wquantiles
from scipy.stats import trim_mean
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent

file_path = PROJECT_DIR / "data" / "state.csv"

state = pd.read_csv(file_path)

print(f"Mean: {state['Population'].mean()}")
print(f"Trimmed mean: {trim_mean(state['Population'], 0.1)}")
print(f"Median: {state['Population'].median()}")

weighted_mean = np.average(state['Murder.Rate'], weights=state['Population'])
weighted_median = wquantiles.median(state['Murder.Rate'], 
                                    weights=state['Population'])
print(f"Weighted mean: {weighted_mean}")
print(f"Weighted median: {weighted_median}")