
import pandas as pd
import matplotlib.pyplot as plt
import os

HERE = os.path.dirname(__file__)
DATA_PATH = os.path.join(os.path.dirname(HERE), "data", "retention_2024.csv")
FIG_DIR = os.path.join(os.path.dirname(HERE), "figures")
os.makedirs(FIG_DIR, exist_ok=True)

INDUSTRY_TARGET = 85.0

# Load data
df = pd.read_csv(DATA_PATH)

# Compute stats
avg_retention = df["RetentionRate"].mean().round(2)

# Save a text summary for quick verification
with open(os.path.join(FIG_DIR, "summary.txt"), "w") as f:
    f.write(f"Average Retention (2024): {avg_retention}\n")
    f.write(f"Industry Target: {INDUSTRY_TARGET}\n")

# Figure 1: Quarterly trend
plt.figure()
plt.plot(df["Quarter"], df["RetentionRate"], marker="o")
plt.title("Customer Retention Rate - 2024 Quarterly Trend")
plt.xlabel("Quarter")
plt.ylabel("Retention Rate")
# Add a horizontal line for the industry target
plt.axhline(INDUSTRY_TARGET, linestyle="--")
plt.tight_layout()
plt.savefig(os.path.join(FIG_DIR, "trend.png"), dpi=120)
plt.close()

# Figure 2: Bars with lines for target and average
plt.figure()
plt.bar(df["Quarter"], df["RetentionRate"])
plt.axhline(INDUSTRY_TARGET, linestyle="--")
plt.axhline(avg_retention, linestyle=":")
plt.title("Retention vs Target (with Average Line)")
plt.xlabel("Quarter")
plt.ylabel("Retention Rate")
plt.tight_layout()
plt.savefig(os.path.join(FIG_DIR, "benchmark.png"), dpi=120)
plt.close()

print(f"Average Retention (2024): {avg_retention}")
print("Figures written to:", FIG_DIR)
