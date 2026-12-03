#Used Gemini to debug the original calculate cost file
#The following script is tweaked such that we can compute
#the group's total usage and cost across the models.

import os
import pandas as pd

frames = []
for f in sorted(os.listdir("logs")):
    if f.endswith(".csv"):
        frames.append(pd.read_csv(f"logs/{f}", skipinitialspace=True))

if not frames:
    print("No CSV files found in logs/.")
    raise SystemExit(0)

df = pd.concat(frames, ignore_index=True)

model_costs = df.groupby("model")["cost_usd"].sum()
total_cost = model_costs.sum()

print(f"Files read: {len(frames)} | Total calls: {len(df)}\n")
print("Total cost for each model:")
print(model_costs.round(6))
print(f"\nTotal cost for all models: ${total_cost:.5f}")