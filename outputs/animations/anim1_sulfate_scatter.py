import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import os

# Get correct paths — works no matter where you run from
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR)
DATA_PATH = os.path.join(BASE_DIR, "data", "water_potability.csv")
OUTPUT_PATH = os.path.join(BASE_DIR, "static", "animation1.gif")

# Load & prep data
df = pd.read_csv(DATA_PATH)
df = df.dropna(subset=["ph", "Solids", "Sulfate"]).copy()
df = df.sort_values("Sulfate")

# Set up plot
fig, ax = plt.subplots(figsize=(8, 5))
ax.set_xlim(df["Solids"].min()/1000, df["Solids"].max()/1000)
ax.set_ylim(df["ph"].min()-0.2, df["ph"].max()+0.2)
ax.set_xlabel("TDS (mg/L × 1000)")
ax.set_ylabel("pH Level")
ax.set_title("pH vs TDS — As Sulfate Level Increases", fontweight="bold")
ax.grid(alpha=0.3)

scatter = ax.scatter([], [], s=20, alpha=0.6, c="#2c5f8a")
text = ax.text(0.02, 0.95, "", transform=ax.transAxes, bbox=dict(boxstyle="round", fc="w"))

def init():
    scatter.set_offsets(np.empty((0, 2)))
    text.set_text("")
    return scatter, text

def update(frame):
    current = df.iloc[:frame+1]
    scatter.set_offsets(np.c_[current["Solids"]/1000, current["ph"]])
    sulfate_val = round(current["Sulfate"].iloc[-1], 1)
    status = "✅ Buffered" if sulfate_val >= 300 else "⚠️ Unbuffered"
    text.set_text(f"Sulfate: {sulfate_val} mg/L  |  {status}")
    return scatter, text

ani = FuncAnimation(
    fig, update, frames=range(0, len(df), 10),
    init_func=init, interval=80, blit=True
)

ani.save(OUTPUT_PATH, writer="pillow", dpi=100)
print(f"✅ Animation saved: {OUTPUT_PATH}")
plt.close()