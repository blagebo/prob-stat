import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent

file_path = PROJECT_DIR / "data" / "state.csv"

state = pd.read_csv(file_path)

print(f"Percentiles: {state[["Murder.Rate"]].quantile([0.05, 0.25, 0.5, 0.75, 0.95])}")

ax = (state['Population'] / 1_000_000).plot.box(figsize=(3, 4))
ax.set_ylabel("Population (millions)")
plt.show()

ax = (state['Population'] / 1_000_000).plot.hist(figsize=(4, 4))
ax.set_xlabel("Population (millions)")
plt.show()

ax = state["Murder.Rate"].plot.hist(density=True, xlim=[0, 12], bins=range(1, 12))
state["Murder.Rate"].plot.density(ax=ax)
ax.set_xlabel("Murder rate (per 100,000)")
plt.show()