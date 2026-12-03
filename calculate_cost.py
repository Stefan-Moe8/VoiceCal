import os
import pandas as pd

df = pd.DataFrame(columns=["label", "model", "input", "cached", "output", "reasoning", "audio_s", "seconds", "cost_usd"])
for f in os.listdir("logs"):
    if f.endswith(".csv"):
        df2 = pd.read_csv(f"logs/{f}")
    df = pd.concat([df, df2], axis=0)


model_costs = df.groupby("model")["cost_usd"].sum()
total_cost = model_costs.sum()

print("Total cost for each model:")
print(model_costs)
print(f"Total cost for all models: {total_cost}")