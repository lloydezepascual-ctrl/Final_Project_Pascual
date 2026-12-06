import pandas as pd
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "water_potability.csv")

# ─── STAGE 1: Load ───
def load_data(path=DATA_PATH):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Dataset not found at {path}. Please download it first.")
    df = pd.read_csv(path)
    required = ["ph", "Solids", "Sulfate", "Hardness"]
    if not all(col in df.columns for col in required):
        raise ValueError("Missing required columns in dataset")
    return df

# ─── STAGE 2: Clean ───
def clean_data(df):
    df = df.dropna(subset=["ph", "Solids", "Sulfate"]).copy()
    df = df.drop_duplicates()
    return df

# ─── STAGE 3: Filter ───
def apply_buffering_filter(df, sulfate_threshold=300):
    df["BufferGroup"] = np.where(
        df["Sulfate"] >= sulfate_threshold,
        "High Sulfate (Buffered)",
        "Low Sulfate (Unbuffered)"
    )
    return df

# ─── STAGE 4: Statistics ───
def compute_statistics(df):
    results = {}
    for g in df["BufferGroup"].unique():
        gdf = df[df["BufferGroup"] == g]
        results[g] = {
            "count": len(gdf),
            "pH_mean": round(np.mean(gdf["ph"]), 4),
            "pH_median": round(np.median(gdf["ph"]), 4),
            "pH_std": round(np.std(gdf["ph"], ddof=1), 4),
            "pH_min": round(np.min(gdf["ph"]), 4),
            "pH_max": round(np.max(gdf["ph"]), 4),
            "TDS_mean": round(np.mean(gdf["Solids"]), 2),
            "TDS_std": round(np.std(gdf["Solids"], ddof=1), 2),
            "corr_pH_TDS": round(np.corrcoef(gdf["ph"], gdf["Solids"])[0, 1], 4)
        }
    return results

# ─── STAGE 5: Full Pipeline ───
def run_analysis():
    df = load_data()
    df_clean = clean_data(df)
    df_filtered = apply_buffering_filter(df_clean)
    stats = compute_statistics(df_filtered)
    return {
        "stats": stats,
        "total_records": len(df_filtered),
        "cleaned_records": len(df_clean),
        "removed_missing": len(df) - len(df_clean)
    }

if __name__ == "__main__":
    try:
        results = run_analysis()
        print("✅ Analysis Complete!")
        print(f"Records analyzed: {results['total_records']}")
        for group, s in results['stats'].items():
            print(f"\n📊 {group}:")
            print(f"  Count: {s['count']}")
            print(f"  pH Mean: {s['pH_mean']} ± {s['pH_std']}")
            print(f"  TDS Mean: {s['TDS_mean']}")
            print(f"  pH–TDS Correlation: {s['corr_pH_TDS']}")
    except FileNotFoundError as e:
        print(f"⚠️  {e}")
        print("👉 Download the dataset from Kaggle and place it in the data/ folder.")