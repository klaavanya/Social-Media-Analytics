import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

os.makedirs("outputs", exist_ok=True)
os.makedirs("charts", exist_ok=True)

# 1. Read the CSV file placed in data/
df = pd.read_csv("data/Students Social Media Addiction.csv")

# 2. Format Student_ID & apply Hybrid encoding
df["Student_ID"] = df["Student_ID"].apply(lambda x: f"STU_{int(x):03d}")
df["Academic_Impact_Num"] = df["Affects_Academic_Performance"].map({"Yes": 1, "No": 0})
df["Academic_Level_Num"] = df["Academic_Level"].map({
    "High School": 1,
    "Undergraduate": 2,
    "Graduate": 3
})

# 3. Assign Risk Tiers based on Addicted_Score (range 2-9)
df["Distraction_Risk_Tier"] = np.select(
    [df["Addicted_Score"] <= 4, df["Addicted_Score"] <= 7, df["Addicted_Score"] >= 8],
    ["Low", "Moderate", "High"],
    default="Moderate"
)

# 4. Export cleaned CSV & 3-tab Excel report to outputs/
df.to_csv("outputs/cleaned_benchmark_data.csv", index=False)

with pd.ExcelWriter("outputs/Benchmark_Social_Media_Report.xlsx", engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="Cleaned_Data", index=False)
    df.describe().round(2).to_excel(writer, sheet_name="Summary_Stats")
    df["Most_Used_Platform"].value_counts().to_frame("Student_Count").to_excel(writer, sheet_name="Platform_Breakdown")

# 5. Chart 10: Risk Tier Distribution (Zero Seaborn FutureWarnings)
plt.figure(figsize=(8, 5), dpi=300)
ax = sns.countplot(
    data=df,
    x="Distraction_Risk_Tier",
    hue="Distraction_Risk_Tier",
    order=["Low", "Moderate", "High"],
    palette={"Low": "#2ecc71", "Moderate": "#f39c12", "High": "#e74c3c"},
    legend=False
)
for p in ax.patches:
    if p.get_height() > 0:
        ax.annotate(f"{int(p.get_height())}", (p.get_x() + p.get_width() / 2., p.get_height()),
                    ha="center", va="bottom", fontweight="bold")
plt.title(f"Benchmark Cohort Risk Tiers (N = {len(df)} | Avg Score = {df['Addicted_Score'].mean():.2f}/9)")
plt.xlabel("Distraction Risk Tier")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.savefig("charts/10_benchmark_risk_tiers.png")
plt.close()

# 6. Chart 11: Most Used Social Media Platforms
plt.figure(figsize=(10, 5), dpi=300)
top_platforms = df["Most_Used_Platform"].value_counts()
ax = sns.barplot(
    x=top_platforms.values,
    y=top_platforms.index,
    hue=top_platforms.index,
    palette="mako",
    legend=False
)
for p in ax.patches:
    if p.get_width() > 0:
        ax.annotate(f"{int(p.get_width())}", (p.get_width(), p.get_y() + p.get_height() / 2.),
                    ha="left", va="center", fontweight="bold")
plt.title("Most Used Social Media Platforms (N = 705)")
plt.xlabel("Number of Students")
plt.ylabel("")
plt.xlim(0, top_platforms.max() * 1.12)
plt.tight_layout()
plt.savefig("charts/11_benchmark_platforms.png")
plt.close()

# 7. Chart 12: Correlation Heatmap (NEW)
plt.figure(figsize=(8, 6), dpi=300)
corr_cols = [
    "Addicted_Score",
    "Avg_Daily_Usage_Hours",
    "Sleep_Hours_Per_Night",
    "Mental_Health_Score",
    "Conflicts_Over_Social_Media",
    "Academic_Impact_Num"
]
corr_matrix = df[corr_cols].corr()
sns.heatmap(corr_matrix, annot=True, fmt=".2f", cmap="RdYlGn_r", vmin=-1, vmax=1, linewidths=0.5)
plt.title("Correlation Matrix: Usage, Sleep, Mental Health & Academic Impact (N = 705)")
plt.xticks(rotation=30, ha="right")
plt.yticks(rotation=0)
plt.tight_layout()
plt.savefig("charts/12_benchmark_correlation_heatmap.png")
plt.close()

print(f"Done! Processed {len(df)} rows and generated Charts 10, 11, and 12 with zero warnings.")