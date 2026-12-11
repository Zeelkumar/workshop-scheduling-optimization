from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "workshop_scheduling_output.xlsx"
IMAGES = ROOT / "images"

IMAGES.mkdir(exist_ok=True)

df = pd.read_excel(DATA)

sns.set_theme(style="whitegrid")

# 1. Workshop scheduling timetable
days = ["Monday", "Tuesday", "Wednesday"]
times = sorted(df["Time"].unique())

fig, ax = plt.subplots(figsize=(14, 6))

for i, row in df.iterrows():
    x = days.index(row["Day"])
    y = times.index(row["Time"])

    ax.scatter(x, y, s=180, color="#2563eb")

ax.set_xticks(range(len(days)), days)
ax.set_yticks(range(len(times)), times)
ax.set_title("Workshop Scheduling Timetable")
ax.set_xlabel("Day")
ax.set_ylabel("Time Slot")

plt.tight_layout()
plt.savefig(IMAGES / "workshop-timetable.png", dpi=200)
plt.close()

# 2. Facilitator workload
plt.figure(figsize=(10, 6))

df["Facilitator ID"].value_counts().plot(
    kind="bar", color="#2563eb"
)

plt.title("Facilitator Workload Distribution")
plt.xlabel("Facilitator")
plt.ylabel("Assigned Sessions")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(IMAGES / "facilitator-workload.png", dpi=200)
plt.close()

# 3. Room usage
plt.figure(figsize=(10, 6))

df["Room"].value_counts().plot(
    kind="barh", color="#059669"
)

plt.title("Workshop Room Usage")
plt.xlabel("Number of Sessions")
plt.ylabel("Room")
plt.tight_layout()
plt.savefig(IMAGES / "room-utilization.png", dpi=200)
plt.close()

# 4. Daily session distribution
plt.figure(figsize=(10, 6))

df["Day"].value_counts().reindex(
    days, fill_value=0
).plot(kind="bar", color="#7c3aed")

plt.title("Daily Workshop Session Distribution")
plt.xlabel("Day")
plt.ylabel("Number of Sessions")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(IMAGES / "daily-sessions.png", dpi=200)
plt.close()

print("All four visualizations generated successfully.")


