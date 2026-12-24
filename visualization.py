"""Generate visualizations for the Digital Services Data Analysis project."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
CHARTS = ROOT / "charts"
CHARTS.mkdir(exist_ok=True)

def load_data():
    telecom = pd.read_csv(DATA / "telecom_data.csv")
    uidai = pd.read_csv(DATA / "uidai_snapshot.csv")
    # Basic validation and cleaning
    telecom = telecom.drop_duplicates().sort_values("year")
    numeric_cols = [
        "total_subscriptions_per_100",
        "urban_subscriptions_per_100",
        "rural_subscriptions_per_100",
    ]
    for col in numeric_cols:
        telecom[col] = pd.to_numeric(telecom[col], errors="coerce")
    telecom = telecom.dropna(subset=["year"] + numeric_cols)
    uidai["value"] = pd.to_numeric(uidai["value"], errors="coerce")
    uidai = uidai.dropna(subset=["indicator", "value"])
    return telecom, uidai

def make_line_chart(df):
    plt.figure(figsize=(10, 6))
    for col, label in [
        ("total_subscriptions_per_100", "Total"),
        ("urban_subscriptions_per_100", "Urban"),
        ("rural_subscriptions_per_100", "Rural"),
    ]:
        plt.plot(df["year"], df[col], marker="o", linewidth=2, label=label)
    plt.title("Internet subscriptions per 100 inhabitants (2015–2025)")
    plt.xlabel("Year"); plt.ylabel("Subscriptions per 100 inhabitants")
    plt.grid(alpha=0.25); plt.legend(); plt.tight_layout()
    plt.savefig(CHARTS / "internet_trend_line.png", dpi=180)
    plt.close()

def make_bar_chart(df):
    latest = df.loc[df["year"].idxmax()]
    labels = ["Total", "Urban", "Rural"]
    values = [
        latest["total_subscriptions_per_100"],
        latest["urban_subscriptions_per_100"],
        latest["rural_subscriptions_per_100"],
    ]
    plt.figure(figsize=(8, 5))
    bars = plt.bar(labels, values)
    plt.title(f"Connectivity comparison ({int(latest['year'])})")
    plt.ylabel("Subscriptions per 100 inhabitants")
    plt.bar_label(bars, fmt="%.2f", padding=3)
    plt.tight_layout()
    plt.savefig(CHARTS / "latest_year_bar.png", dpi=180)
    plt.close()

def make_uidai_chart(df):
    # These snapshot indicators have different meanings and may cover different periods.
    # A log scale helps display the wide range; this is descriptive only.
    ordered = df.sort_values("value")
    plt.figure(figsize=(10, 6))
    plt.barh(ordered["indicator"], ordered["value"])
    plt.xscale("log")
    plt.title("UIDAI dashboard snapshot indicators (crore; log scale)")
    plt.xlabel("Value (crore, logarithmic scale)")
    plt.tight_layout()
    plt.savefig(CHARTS / "uidai_snapshot_log_bar.png", dpi=180)
    plt.close()

def make_heatmap(df):
    cols = [
        "total_subscriptions_per_100",
        "urban_subscriptions_per_100",
        "rural_subscriptions_per_100",
    ]
    corr = df[cols].corr()
    plt.figure(figsize=(7, 5))
    sns.heatmap(corr, annot=True, cmap="Blues", vmin=-1, vmax=1, fmt=".2f")
    plt.title("Correlation between connectivity series")
    plt.tight_layout()
    plt.savefig(CHARTS / "connectivity_correlation_heatmap.png", dpi=180)
    plt.close()

def main():
    telecom, uidai = load_data()
    make_line_chart(telecom)
    make_bar_chart(telecom)
    make_uidai_chart(uidai)
    make_heatmap(telecom)
    first = telecom.iloc[0]
    last = telecom.iloc[-1]
    print("Charts saved to:", CHARTS)
    print(f"Total subscriptions per 100: {first.total_subscriptions_per_100:.2f} (2015) "
          f"to {last.total_subscriptions_per_100:.2f} (2025).")
    print(f"Urban-rural gap in 2025: "
          f"{last.urban_subscriptions_per_100 - last.rural_subscriptions_per_100:.2f}.")
    print("Reminder: subscriptions per 100 are not unique-user penetration rates.")
    print("Reminder: verify UIDAI snapshot values and their reporting period before submission.")

if __name__ == "__main__":
    main()
