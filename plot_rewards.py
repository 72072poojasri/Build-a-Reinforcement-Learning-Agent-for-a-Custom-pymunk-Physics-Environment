import pandas as pd
import matplotlib.pyplot as plt

# Load data
shaped = pd.read_csv("logs/shaped.csv", skiprows=1)
baseline = pd.read_csv("logs/baseline.csv", skiprows=1)

# Rename columns
shaped.columns = ["reward", "length", "time"]
baseline.columns = ["reward", "length", "time"]

# 🔥 Use episode index
x1 = range(len(shaped))
x2 = range(len(baseline))

# 🔥 Add slight smoothing
shaped["reward"] = shaped["reward"].rolling(5, min_periods=1).mean()
baseline["reward"] = baseline["reward"].rolling(5, min_periods=1).mean()

# Plot
plt.plot(x1, shaped["reward"], label="Shaped Reward", marker='o')
plt.plot(x2, baseline["reward"], label="Baseline Reward", marker='o')

plt.xlabel("Episodes")
plt.ylabel("Reward")
plt.title("Reward Comparison")
plt.legend()

plt.savefig("reward_comparison.png")
print("✅ FINAL GRAPH (VISIBLE) GENERATED")