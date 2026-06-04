import pandas as pd
import matplotlib.pyplot as plt

# ==========================
# Load Dataset
# ==========================
df = pd.read_csv("data/players.csv")

# Convert Avg column to numeric
df["Avg"] = pd.to_numeric(df["Avg"], errors="coerce")

# ==========================
# Top 10 Run Scorers
# ==========================
top_runs = df.sort_values(by="Runs", ascending=False).head(10)

print("\n🏏 TOP 10 RUN SCORERS")
print(top_runs[["Player", "Runs"]])

plt.figure(figsize=(10, 5))
plt.bar(top_runs["Player"], top_runs["Runs"])
plt.title("Top 10 Run Scorers")
plt.xlabel("Players")
plt.ylabel("Runs")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("graphs/top_run_scorers.png")
plt.show()

# ==========================
# Top 10 Batting Averages
# ==========================
top_avg = df.sort_values(by="Avg", ascending=False).head(10)

print("\n🏏 TOP 10 BATTING AVERAGES")
print(top_avg[["Player", "Avg"]])

plt.figure(figsize=(10, 5))
plt.bar(top_avg["Player"], top_avg["Avg"])
plt.title("Top 10 Batting Averages")
plt.xlabel("Players")
plt.ylabel("Average")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("graphs/top_batting_average.png")
plt.show()

# ==========================
# Top 10 Strike Rates
# ==========================
top_sr = df.sort_values(by="SR", ascending=False).head(10)

print("\n⚡ TOP 10 STRIKE RATES")
print(top_sr[["Player", "SR"]])

plt.figure(figsize=(10, 5))
plt.bar(top_sr["Player"], top_sr["SR"])
plt.title("Top 10 Strike Rates")
plt.xlabel("Players")
plt.ylabel("Strike Rate")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("graphs/top_strike_rate.png")
plt.show()

# ==========================
# Top 10 Players With Most Fours
# ==========================
top_fours = df.sort_values(by="4s", ascending=False).head(10)

print("\n🏏 TOP 10 PLAYERS WITH MOST FOURS")
print(top_fours[["Player", "4s"]])

plt.figure(figsize=(10, 5))
plt.bar(top_fours["Player"], top_fours["4s"])
plt.title("Top 10 Players With Most Fours")
plt.xlabel("Players")
plt.ylabel("Number of Fours")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("graphs/top_fours.png")
plt.show()

# ==========================
# Top 10 Players With Most Sixes
# ==========================
top_sixes = df.sort_values(by="6s", ascending=False).head(10)

print("\n🚀 TOP 10 PLAYERS WITH MOST SIXES")
print(top_sixes[["Player", "6s"]])

plt.figure(figsize=(10, 5))
plt.bar(top_sixes["Player"], top_sixes["6s"])
plt.title("Top 10 Players With Most Sixes")
plt.xlabel("Players")
plt.ylabel("Number of Sixes")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("graphs/top_sixes.png")
plt.show()

# ==========================
# Project Insights
# ==========================
print("\n📊 PROJECT INSIGHTS")

highest_run_scorer = df.loc[df["Runs"].idxmax(), "Player"]
print(f"Highest Run Scorer: {highest_run_scorer}")

highest_avg_player = df.loc[df["Avg"].idxmax(), "Player"]
print(f"Highest Batting Average: {highest_avg_player}")

highest_sr_player = df.loc[df["SR"].idxmax(), "Player"]
print(f"Highest Strike Rate: {highest_sr_player}")

most_fours_player = df.loc[df["4s"].idxmax(), "Player"]
print(f"Most Fours: {most_fours_player}")

most_sixes_player = df.loc[df["6s"].idxmax(), "Player"]
print(f"Most Sixes: {most_sixes_player}")

print("\n✅ Analysis Completed Successfully")