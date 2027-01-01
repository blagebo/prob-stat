import pandas as pd
from statsmodels import robust
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent

file_path = PROJECT_DIR / "data" / "state.csv"

state = pd.read_csv(file_path)

print(f"Standard deviation: {state['Population'].std()}")
IQR = state['Population'].quantile(0.75) - state['Population'].quantile(0.25)
print(f"IQR: {IQR}")
print(f"MAD: {robust.scale.mad(state['Population'])}")