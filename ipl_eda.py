import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")

print("✅ Libraries Loaded")

# ============================================
# LOAD DATA
# ============================================
try:
    matches = pd.read_csv("matches.csv")
    deliveries = pd.read_csv("deliveries.csv")
    print("✅ Dataset Loaded")
except:
    print("❌ Error: CSV files not found")
    exit()

# ============================================
# CHECK COLUMNS (IMPORTANT FIX)
# ============================================
print("\nColumns in matches dataset:")
print(matches.columns)

# ============================================
# HANDLE DATE COLUMN SAFELY
# ============================================
if 'date' in matches.columns:
    matches['date'] = pd.to_datetime(matches['date'], errors='coerce')
elif 'match_date' in matches.columns:
    matches['match_date'] = pd.to_datetime(matches['match_date'], errors='coerce')

# ============================================
# CLEAN DATA
# ============================================
matches.dropna(inplace=True)
deliveries.dropna(inplace=True)

print("✅ Data Cleaned")

# ============================================
# GRAPH 1: MOST WINNING TEAMS
# ============================================
wins = matches['winner'].value_counts()

plt.figure()
wins.plot(kind='bar')
plt.title("Most Winning Teams in IPL")
plt.xlabel("Teams")
plt.ylabel("Wins")
plt.xticks(rotation=75)
plt.show()

print("🏆 Top Team:", wins.idxmax())

# ============================================
# GRAPH 2: TOP RUN SCORERS
# ============================================
top_scorers = deliveries.groupby('batsman')['batsman_runs'].sum().sort_values(ascending=False).head(10)

plt.figure()
top_scorers.plot(kind='bar')
plt.title("Top 10 Run Scorers")
plt.xlabel("Players")
plt.ylabel("Runs")
plt.xticks(rotation=75)
plt.show()

print("🔥 Top Scorer:", top_scorers.idxmax())

# ============================================
# GRAPH 3: STADIUM ANALYSIS
# ============================================
venues = matches['venue'].value_counts().head(10)

plt.figure()
venues.plot(kind='bar')
plt.title("Top Stadiums")
plt.xlabel("Stadium")
plt.ylabel("Matches")
plt.xticks(rotation=75)
plt.show()

print("🏟️ Top Stadium:", venues.idxmax())

# ============================================
# GRAPH 4: MATCHES PER SEASON
# ============================================
season_matches = matches['season'].value_counts().sort_index()

plt.figure()
season_matches.plot(marker='o')
plt.title("Matches per Season")
plt.xlabel("Season")
plt.ylabel("Matches")
plt.show()

# ============================================
# GRAPH 5: TOSS DECISION
# ============================================
plt.figure()
sns.countplot(x='toss_decision', data=matches)
plt.title("Toss Decision (Bat / Field)")
plt.show()

# ============================================
# GRAPH 6: TOSS IMPACT (PIE CHART)
# ============================================
toss_win = matches[matches['toss_winner'] == matches['winner']]
toss_percent = (len(toss_win) / len(matches)) * 100

plt.figure()
plt.pie(
    [len(toss_win), len(matches) - len(toss_win)],
    labels=["Won Match", "Lost Match"],
    autopct='%1.1f%%'
)
plt.title("Toss Impact")
plt.show()

print("🎯 Toss Impact: {:.2f}%".format(toss_percent))

# ============================================
# GRAPH 7: TOP SIX HITTERS
# ============================================
sixes = deliveries[deliveries['batsman_runs'] == 6]
top_six = sixes['batsman'].value_counts().head(10)

plt.figure()
top_six.plot(kind='bar')
plt.title("Top Six Hitters")
plt.xlabel("Players")
plt.ylabel("Sixes")
plt.xticks(rotation=75)
plt.show()

# ============================================
# GRAPH 8: PLAYER OF MATCH
# ============================================
pom = matches['player_of_match'].value_counts().head(10)

plt.figure()
pom.plot(kind='bar')
plt.title("Top Player of the Match")
plt.xlabel("Players")
plt.ylabel("Awards")
plt.xticks(rotation=75)
plt.show()

# ============================================
# GRAPH 9: HEATMAP
# ============================================
plt.figure()
sns.heatmap(matches.corr(numeric_only=True), annot=True)
plt.title("Correlation Heatmap")
plt.show()

# ============================================
# FINAL OUTPUT
# ============================================
print("\n===== FINAL INSIGHTS =====")
print("🏆 Most Winning Team:", wins.idxmax())
print("🔥 Top Scorer:", top_scorers.idxmax())
print("💥 Most Sixes:", top_six.idxmax())
print("🏟️ Top Stadium:", venues.idxmax())
print("🎯 Toss Impact: {:.2f}%".format(toss_percent))

print("\n✅ Project Executed Successfully 🎉")