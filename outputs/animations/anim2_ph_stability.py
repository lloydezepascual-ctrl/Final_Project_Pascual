import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import seaborn as sns

# === DIREKTONG LOKASYON NG FILES MO — WALANG HULAAN ===
DATA_PATH = r"C:\Users\Administrator\Desktop\EDS_4321_Pascual\data\water_potability.csv"
OUTPUT_PATH = r"C:\Users\Administrator\Desktop\EDS_4321_Pascual\static\animation2.gif"

# Load data
df = pd.read_csv(DATA_PATH)
df = df.dropna(subset=["ph", "Sulfate"]).copy()
df["BufferGroup"] = ["Buffered" if s >= 300 else "Unbuffered" for s in df["Sulfate"]]
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

fig, ax = plt.subplots(figsize=(7, 5.5))

def init():
    ax.clear()
    ax.set_ylim(5.0, 9.0)
    ax.set_ylabel("pH Level")
    ax.set_title("pH Stability — Buffered vs Unbuffered", fontweight="bold")
    return ax,

def update(frame):
    ax.clear()
    ax.set_ylim(5.0, 9.0)
    ax.set_ylabel("pH Level")
    ax.set_title("pH Stability — Buffered vs Unbuffered", fontweight="bold")
    
    current = df.iloc[:frame+10]
    groups = ["Unbuffered", "Buffered"]
    colors = ["#e74c3c", "#2c5f8a"]
    data_to_plot = [current[current["BufferGroup"] == g]["ph"].values for g in groups]
    
    bp = ax.boxplot(data_to_plot, labels=groups, patch_artist=True, widths=0.5)
    for patch, color in zip(bp["boxes"], colors):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)
    
    n1 = len(current[current["BufferGroup"] == "Unbuffered"])
    n2 = len(current[current["BufferGroup"] == "Buffered"])
    ax.text(1, 8.7, f"n = {n1}", ha="center", fontsize=10)
    ax.text(2, 8.7, f"n = {n2}", ha="center", fontsize=10)
    
    return ax,

ani = FuncAnimation(
    fig, update, frames=range(0, len(df), 20),
    init_func=init, interval=150, blit=True
)

ani.save(OUTPUT_PATH, writer="pillow", dpi=100)
print("✅ DONE! Check your static folder for animation2.gif")
plt.close()
