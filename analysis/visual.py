import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# === JUST TELL IT EXACTLY WHERE THE FILE IS ===
BASE_DIR = r"C:\Users\Administrator\Desktop\EDS_4321_Pascual"
DATA_PATH = os.path.join(BASE_DIR, "data", "water_potability.csv")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs", "static")

os.makedirs(OUTPUT_DIR, exist_ok=True)

plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("Set2")

# Load data
df = pd.read_csv(DATA_PATH)
df = df.dropna(subset=["ph", "Solids", "Sulfate"]).copy()
df["BufferGroup"] = np.where(df["Sulfate"] >= 300,
                              "High Sulfate (Buffered)",
                              "Low Sulfate (Unbuffered)")

# Chart 1
print("📊 Making Chart 1...")
plt.figure(figsize=(10, 6))
colors = {"High Sulfate (Buffered)": "#2c5f8a", "Low Sulfate (Unbuffered)": "#e74c3c"}
for group, gdf in df.groupby("BufferGroup"):
    plt.scatter(gdf["Solids"] / 1000, gdf["ph"], alpha=0.4, s=30, label=group, color=colors[group])
plt.xlabel("TDS (×1000 mg/L)")
plt.ylabel("pH Level")
plt.title("pH vs TDS by Sulfate Group")
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "chart1_ph_vs_tds.png"), dpi=150)
plt.close()

# Chart 2
print("📊 Making Chart 2...")
plt.figure(figsize=(8, 6))
sns.boxplot(data=df, x="BufferGroup", y="ph", palette=["#e74c3c", "#2c5f8a"])
plt.xlabel("Sulfate Group")
plt.ylabel("pH Level")
plt.title("pH Stability Comparison")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "chart2_ph_boxplot.png"), dpi=150)
plt.close()

# Chart 3
print("📊 Making Chart 3...")
plt.figure(figsize=(8, 7))
corr_df = df[["ph", "Solids", "Sulfate", "Hardness"]].corr()
sns.heatmap(corr_df, annot=True, cmap="Blues", vmin=-1, vmax=1, fmt=".3f", square=True)
plt.title("Correlation Matrix")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "chart3_correlation.png"), dpi=150)
plt.close()

print("✅ DONE! Check outputs/static folder!")