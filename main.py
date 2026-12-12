import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

os.makedirs("charts", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

file_path = "data/Social Media Analytics Public.xlsx"
df = pd.read_excel(file_path, sheet_name="Sheet1")

df.columns = df.columns.str.strip()
df = df.dropna(how="all")
df = df.drop_duplicates()

question_cols = df.columns[3:].tolist()
df[question_cols] = df[question_cols].fillna("No Response")

short_labels = [
    "Q1: Daily Instagram Time", "Q2: Unplanned Open While Studying",
    "Q3: Postponed Assignment", "Q4: Spent More Time Than Planned",
    "Q5: Reels Distraction", "Q6: Check Notifications in Class",
    "Q7: Stayed Awake Late Scrolling", "Q8: Delayed Starting Study",
    "Q9: Reduces Academic Task Time", "Q10: Regretted Neglecting Studies",
    "Q11: Hard to Stop Once Started", "Q12: Last-Minute Assignments",
    "Q13: Interrupt Study Sessions", "Q14: Breaks Study Timetable",
    "Q15: Reducing Improves Productivity"
]

summary_rows = []
for q_col, short_name in zip(question_cols, short_labels):
    counts = df[q_col].value_counts()
    percents = (df[q_col].value_counts(normalize=True) * 100).round(2)
    for response_option in counts.index:
        summary_rows.append({
            "Question_ID": short_name.split(":")[0],
            "Topic": short_name.split(": ")[1],
            "Full_Question": q_col,
            "Response": response_option,
            "Count": counts[response_option],
            "Percentage (%)": percents[response_option]
        })

summary_df = pd.DataFrame(summary_rows)

positive_habit_triggers = [
    "strongly agree", "agree", "always", "often",
    "frequently", "yes", "more than", "3–4", "4+"
]

def calculate_distraction_score(row):
    return sum(
        1 for q in question_cols[:-1]
        if any(t in str(row[q]).lower() for t in positive_habit_triggers)
    )

df["Distraction_Habit_Score"] = df.apply(calculate_distraction_score, axis=1)

def assign_risk_tier(score):
    if score <= 4:
        return "Low Distraction (0–4)"
    elif score <= 9:
        return "Moderate Distraction (5–9)"
    return "High Distraction (10–14)"

df["Distraction_Risk_Tier"] = df["Distraction_Habit_Score"].apply(assign_risk_tier)

export_df = df.copy()
export_df["Student_ID"] = [f"STU_{i+1:03d}" for i in range(len(export_df))]
cols_to_export = ["Student_ID", "Timestamp", "Distraction_Habit_Score", "Distraction_Risk_Tier"] + question_cols
export_df[cols_to_export].to_csv("outputs/cleaned_survey_data.csv", index=False)

with pd.ExcelWriter("outputs/Instagram_Academic_Impact_Report.xlsx", engine="openpyxl") as writer:
    summary_df.to_excel(writer, sheet_name="Question_Breakdown", index=False)
    pivot_df = summary_df.pivot(index=["Question_ID", "Topic"], columns="Response", values="Percentage (%)").fillna(0)
    pivot_df.to_excel(writer, sheet_name="Percentage_Matrix")
    kpi_df = pd.DataFrame({
        "Metric": [
            "Total Valid Responses", "Average Distraction Habit Score (0-14)",
            "Highest Distraction Score Recorded", "Lowest Distraction Score Recorded",
            "High Distraction Students Count", "Moderate Distraction Students Count",
            "Low Distraction Students Count"
        ],
        "Value": [
            len(df), round(df["Distraction_Habit_Score"].mean(), 2),
            df["Distraction_Habit_Score"].max(), df["Distraction_Habit_Score"].min(),
            (df["Distraction_Risk_Tier"] == "High Distraction (10–14)").sum(),
            (df["Distraction_Risk_Tier"] == "Moderate Distraction (5–9)").sum(),
            (df["Distraction_Risk_Tier"] == "Low Distraction (0–4)").sum()
        ]
    })
    kpi_df.to_excel(writer, sheet_name="Executive_Summary", index=False)

sns.set_theme(style="whitegrid")

def save_question_chart(col_name, title, filename, palette="viridis"):
    plt.figure(figsize=(9, 5))
    order = df[col_name].value_counts().index
    ax = sns.countplot(data=df, y=col_name, order=order, hue=col_name, palette=palette, legend=False)
    total = len(df)
    for p in ax.patches:
        width = p.get_width()
        ax.annotate(f" {int(width)} ({width/total*100:.1f}%)", (width, p.get_y() + p.get_height()/2), va="center", fontsize=10, fontweight="bold")
    plt.title(title, fontsize=13, fontweight="bold", pad=12)
    plt.xlabel("Number of Students")
    plt.ylabel("")
    plt.xlim(0, df[col_name].value_counts().max() * 1.25)
    plt.tight_layout()
    plt.savefig(f"charts/{filename}", dpi=300)
    plt.close()

save_question_chart(question_cols[0], "Q1: Daily Time Spent Scrolling Instagram", "1_daily_instagram_time.png", "Blues_r")
save_question_chart(question_cols[4], "Q5: Do Instagram Reels Distract From Studying?", "2_reels_distraction.png", "magma")
save_question_chart(question_cols[2], "Q3: Postponing Assignments Due to Instagram", "3_postponed_assignments.png", "crest")
save_question_chart(question_cols[6], "Q7: Staying Awake Late Scrolling Instead of Preparing", "4_late_night_scrolling.png", "flare")
save_question_chart(question_cols[14], "Q15: Reducing Instagram Improves Academic Productivity", "5_productivity_belief.png", "viridis")

plt.figure(figsize=(12, 8))
heatmap_data = summary_df.pivot(index="Topic", columns="Response", values="Percentage (%)").fillna(0)
heatmap_data = heatmap_data.reindex([s.split(": ")[1] for s in short_labels])
sns.heatmap(heatmap_data, annot=True, fmt=".1f", cmap="YlGnBu", cbar_kws={"label": "Percentage of Students (%)"})
plt.title("Overall Survey Response Matrix Across All 15 Questions (%)", fontsize=14, fontweight="bold", pad=15)
plt.xlabel("Survey Response")
plt.ylabel("Survey Topic")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig("charts/6_all_questions_heatmap.png", dpi=300)
plt.close()

plt.figure(figsize=(9, 5))
tier_order = ["Low Distraction (0–4)", "Moderate Distraction (5–9)", "High Distraction (10–14)"]
existing_tiers = [t for t in tier_order if t in df["Distraction_Risk_Tier"].unique()]
ax7 = sns.countplot(
    data=df, x="Distraction_Risk_Tier", order=existing_tiers,
    hue="Distraction_Risk_Tier", palette=["#2ecc71", "#f39c12", "#e74c3c"][:len(existing_tiers)], legend=False
)
for p in ax7.patches:
    height = p.get_height()
    ax7.annotate(f"{int(height)} students\n({height/len(df)*100:.1f}%)",
                 (p.get_x() + p.get_width()/2., height), ha="center", va="bottom", fontsize=10, fontweight="bold")
plt.title("Student Segmentation by Academic Distraction Risk Tier", fontsize=13, fontweight="bold", pad=12)
plt.xlabel("Distraction Risk Category")
plt.ylabel("Number of Students")
plt.ylim(0, df["Distraction_Risk_Tier"].value_counts().max() * 1.25)
plt.tight_layout()
plt.savefig("charts/7_distraction_risk_tiers.png", dpi=300)
plt.close()

trigger_rates = []
for q_col, short_name in zip(question_cols[:-1], short_labels[:-1]):
    triggered = df[q_col].apply(lambda x: any(t in str(x).lower() for t in positive_habit_triggers)).mean() * 100
    trigger_rates.append({"Habit": short_name, "Affected_Pct": round(triggered, 1)})

trigger_df = pd.DataFrame(trigger_rates).sort_values(by="Affected_Pct", ascending=False)
plt.figure(figsize=(10, 6))
ax8 = sns.barplot(data=trigger_df, x="Affected_Pct", y="Habit", hue="Habit", palette="Reds_r", legend=False)
for p in ax8.patches:
    w = p.get_width()
    ax8.annotate(f" {w:.1f}%", (w, p.get_y() + p.get_height()/2), va="center", fontsize=9, fontweight="bold")
plt.title("Ranking of Instagram Distraction Behaviors (% of Students Affected)", fontsize=13, fontweight="bold", pad=12)
plt.xlabel("Percentage of Students Reporting Habit (%)")
plt.ylabel("")
plt.xlim(0, 115)
plt.tight_layout()
plt.savefig("charts/8_top_distraction_behaviors_ranked.png", dpi=300)
plt.close()

plt.figure(figsize=(9, 5))
sns.boxplot(data=df, x=question_cols[0], y="Distraction_Habit_Score", hue=question_cols[0], palette="coolwarm", legend=False)
sns.stripplot(data=df, x=question_cols[0], y="Distraction_Habit_Score", color="black", size=7, jitter=True)
plt.title("Daily Instagram Usage vs. Overall Academic Distraction Score", fontsize=13, fontweight="bold", pad=12)
plt.xlabel("Daily Time Spent Scrolling Instagram (Q1)")
plt.ylabel("Distraction Habit Score (0–14)")
plt.xticks(rotation=20, ha="right")
plt.tight_layout()
plt.savefig("charts/9_daily_usage_vs_distraction_score.png", dpi=300)
plt.close()

print("Success! Generated all 9 high-resolution charts in 'charts/' and updated 'outputs/'.")