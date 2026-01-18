import pandas as pd
import matplotlib.pyplot as plt

CSV_PATH = "nixpkgs_stats.csv"
PLOT_PATH = "nixpkgs_stats.png"

df = pd.read_csv(CSV_PATH, parse_dates=["timestamp"])

plt.figure(figsize=(10, 5))
plt.plot(df["timestamp"], df["open_prs"], label="Open PRs")
plt.plot(df["timestamp"], df["open_issues"], label="Open Issues")

plt.xlabel("Time (UTC)")
plt.ylabel("Count")
plt.title("NixOS/nixpkgs Open PRs and Issues Over Time")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(PLOT_PATH)
plt.close()

print(f"Plot written to {PLOT_PATH}")
