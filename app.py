import streamlit as st
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import io
import os

st.set_page_config(page_title="Social Media & Academic Impact Analytics", layout="wide")

# --- HIDE STREAMLIT DEPLOY BUTTON, MENU & FOOTER ---
st.markdown(
    """
    <style>
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        .stAppDeployButton, .stDeployButton, [data-testid="stMainMenu"] {display: none;}
    </style>
    """,
    unsafe_allow_html=True,
)

# --- LOAD DATASETS ---
df_primary = pd.read_csv("outputs/cleaned_survey_data.csv")
df_benchmark = pd.read_csv("outputs/cleaned_benchmark_data.csv")

# --- HELPER: GENERATE 1-PAGE EXECUTIVE PDF REPORT IN MEMORY ---
def build_pdf_report(dataset_label, active_df, active_score_col, active_max_score):
    buf = io.BytesIO()
    with PdfPages(buf) as pdf:
        fig, ax = plt.subplots(figsize=(8.27, 11.69))  # A4 portrait
        ax.axis("off")

        avg_val = active_df[active_score_col].mean()
        t_str = active_df["Distraction_Risk_Tier"].astype(str)
        low_s = t_str.str.startswith("Low").mean() * 100
        mod_s = t_str.str.startswith("Moderate").mean() * 100
        high_s = t_str.str.startswith("High").mean() * 100

        lines = [
            ("Instagram & Social Media Academic Impact Report", 16, "bold", 0.93),
            (f"Cohort: {dataset_label}  |  Total Anonymized Records: {len(active_df)}", 11, "normal", 0.89),
            ("1. Executive KPI Summary", 13, "bold", 0.82),
            (f"• Average Distraction / Addiction Score: {avg_val:.2f} / {active_max_score}", 11, "normal", 0.78),
            (f"• Low Risk Share: {low_s:.1f}%", 11, "normal", 0.74),
            (f"• Moderate Risk Share: {mod_s:.1f}%", 11, "normal", 0.70),
            (f"• High Risk Share: {high_s:.1f}%", 11, "normal", 0.66),
            ("2. Cross-Cohort Validation (Primary N=17 vs. Benchmark N=705)", 13, "bold", 0.58),
            ("• Primary Instagram Survey (N=17): 58.8% Low | 35.3% Moderate | 5.9% High", 11, "normal", 0.54),
            ("• Global Benchmark Dataset (N=705): 14.2% Low | 57.6% Moderate | 28.2% High", 11, "normal", 0.50),
            ("3. Data Governance & Methodology Note", 13, "bold", 0.42),
            ("All student identifiers were anonymized (STU_001+) prior to scoring and", 10, "normal", 0.38),
            ("risk-tier segmentation for academic and portfolio analytics.", 10, "normal", 0.35),
        ]

        for text, size, weight, y_pos in lines:
            ax.text(0.08, y_pos, text, fontsize=size, fontweight=weight, transform=ax.transAxes)

        pdf.savefig(fig, bbox_inches="tight")
        plt.close(fig)

    buf.seek(0)
    return buf.getvalue()

# --- 1. SIDEBAR (DATASET SWITCHER + CSV, PDF & EXCEL DOWNLOADS) ---
st.sidebar.header("🎛️ Dashboard Controls")

dataset_choice = st.sidebar.selectbox(
    "Choose Active Dataset",
    ["Primary Survey (17 Students)", "Global Benchmark (705 Students)"]
)

if dataset_choice == "Primary Survey (17 Students)":
    df = df_primary.copy()
    score_col = "Distraction_Habit_Score"
    max_score = 14
    excel_report_path = "outputs/Instagram_Academic_Impact_Report.xlsx"
    pdf_filename = "Primary_Survey_Executive_Report.pdf"
else:
    df = df_benchmark.copy()
    score_col = "Addicted_Score"
    max_score = 9
    excel_report_path = "outputs/Benchmark_Social_Media_Report.xlsx"
    pdf_filename = "Global_Benchmark_Executive_Report.pdf"

st.sidebar.divider()
st.sidebar.subheader("📥 Download Reports")

# 1. CSV Download
st.sidebar.download_button(
    label="Download Cleaned CSV (.csv)",
    data=df.to_csv(index=False).encode("utf-8"),
    file_name=f"{score_col}_cleaned.csv",
    mime="text/csv",
)

# 2. PDF Report Download
pdf_bytes = build_pdf_report(dataset_choice, df, score_col, max_score)
st.sidebar.download_button(
    label="Download PDF Report (.pdf)",
    data=pdf_bytes,
    file_name=pdf_filename,
    mime="application/pdf",
)

# 3. Excel Report Download (if generated on disk)
if os.path.exists(excel_report_path):
    with open(excel_report_path, "rb") as f:
        st.sidebar.download_button(
            label="Download Excel Report (.xlsx)",
            data=f.read(),
            file_name=os.path.basename(excel_report_path),
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )

# --- HEADER ---
st.title("📊 Instagram & Social Media Academic Impact Dashboard")
st.caption(f"Active Dataset: **{dataset_choice}** | Total Records: **{len(df)}**")

# --- 2. TOP KPI METRIC CARDS ---
col1, col2, col3, col4 = st.columns(4)
avg_score = df[score_col].mean()

tier_str = df["Distraction_Risk_Tier"].astype(str)
low_pct = tier_str.str.startswith("Low").mean() * 100
mod_pct = tier_str.str.startswith("Moderate").mean() * 100
high_pct = tier_str.str.startswith("High").mean() * 100

col1.metric("Total Students", f"{len(df)}")
col2.metric("Average Score", f"{avg_score:.2f} / {max_score}")
col3.metric("Low Risk Share", f"{low_pct:.1f}%")
col4.metric("Moderate + High Risk", f"{(mod_pct + high_pct):.1f}%")

st.divider()

# --- 3. VARIED CORE VISUALIZATIONS (DONUT + HISTOGRAM) ---
tier_colors = {
    "Low": "#2ecc71",
    "Low Distraction (0–4)": "#2ecc71",
    "Moderate": "#f39c12",
    "Moderate Distraction (5–9)": "#f39c12",
    "High": "#e74c3c",
    "High Distraction (10–14)": "#e74c3c",
}
plotly_config = {"displayModeBar": False}

c_left, c_right = st.columns(2)

with c_left:
    st.subheader("1. Risk Tier Share (Donut Chart)")
    fig_pie = px.pie(
        df,
        names="Distraction_Risk_Tier",
        color="Distraction_Risk_Tier",
        color_discrete_map=tier_colors,
        hole=0.45
    )
    st.plotly_chart(fig_pie, use_container_width=True, config=plotly_config, key="risk_donut_chart")

with c_right:
    st.subheader("2. Score Distribution (Histogram)")
    fig_hist = px.histogram(
        df,
        x=score_col,
        color="Distraction_Risk_Tier",
        color_discrete_map=tier_colors,
        barmode="overlay"
    )
    fig_hist.add_vline(x=avg_score, line_dash="dash", annotation_text=f"Mean: {avg_score:.2f}")
    st.plotly_chart(fig_hist, use_container_width=True, config=plotly_config, key="score_hist_chart")

st.divider()

# --- 4. VARIED DATASET-SPECIFIC CHARTS ---
ignore_cols = {"Student_ID", score_col, "Distraction_Risk_Tier", "Academic_Impact_Num", "Academic_Level_Num"}
explorable_cols = [c for c in df.columns if c not in ignore_cols]

if dataset_choice == "Primary Survey (17 Students)":
    q1_col = explorable_cols[0]
    q2_col = explorable_cols[1]
    q3_col = explorable_cols[2]

    st.subheader("3. Daily Usage vs. Distraction Score (Box Plot)")
    fig_box = px.box(
        df,
        x=q1_col,
        y=score_col,
        color=q1_col,
        points="all",
        title=q1_col
    )
    fig_box.update_layout(showlegend=False, xaxis_title="", yaxis_title="Distraction Score (0–14)")
    st.plotly_chart(fig_box, use_container_width=True, config=plotly_config, key="primary_box_chart")

    st.divider()

    b_left, b_right = st.columns(2)
    with b_left:
        st.subheader("4. Study Focus Impact (Pie Chart)")
        fig_q2 = px.pie(df, names=q2_col, title=q2_col)
        st.plotly_chart(fig_q2, use_container_width=True, config=plotly_config, key="primary_q2_pie")

    with b_right:
        st.subheader("5. Scroll Habit Breakdown (Vertical Bar)")
        q3_counts = df[q3_col].value_counts().reset_index()
        q3_counts.columns = ["Response", "Students"]
        fig_q3 = px.bar(
            q3_counts, x="Response", y="Students", text="Students", color="Response", title=q3_col
        )
        fig_q3.update_traces(textposition="outside")
        fig_q3.update_layout(showlegend=False, xaxis_title="", yaxis_range=[0, q3_counts["Students"].max() * 1.2])
        st.plotly_chart(fig_q3, use_container_width=True, config=plotly_config, key="primary_q3_bar")

else:
    st.subheader("3. Daily Usage vs. Sleep Hours (Scatter Plot)")
    fig_scatter = px.scatter(
        df,
        x="Avg_Daily_Usage_Hours",
        y="Sleep_Hours_Per_Night",
        color="Distraction_Risk_Tier",
        color_discrete_map=tier_colors,
        size="Addicted_Score",
        hover_data=["Most_Used_Platform", "Academic_Level"]
    )
    st.plotly_chart(fig_scatter, use_container_width=True, config=plotly_config, key="bench_scatter_chart")

    st.divider()

    b_left, b_right = st.columns(2)
    with b_left:
        st.subheader("4. Most Used Platforms (Horizontal Bar)")
        plat_counts = df["Most_Used_Platform"].value_counts().reset_index()
        plat_counts.columns = ["Platform", "Students"]
        fig_plat = px.bar(
            plat_counts, x="Students", y="Platform", orientation="h", text="Students", color="Platform"
        )
        fig_plat.update_traces(textposition="outside")
        fig_plat.update_layout(showlegend=False, yaxis_title="", xaxis_range=[0, plat_counts["Students"].max() * 1.18])
        st.plotly_chart(fig_plat, use_container_width=True, config=plotly_config, key="bench_plat_bar")

    with b_right:
        st.subheader("5. Academic Performance Affected? (Pie Chart)")
        fig_acad = px.pie(
            df, names="Affects_Academic_Performance",
            color="Affects_Academic_Performance",
            color_discrete_map={"Yes": "#e74c3c", "No": "#2ecc71"}
        )
        st.plotly_chart(fig_acad, use_container_width=True, config=plotly_config, key="bench_acad_pie")

st.divider()

# --- 5. INTERACTIVE QUESTION / VARIABLE EXPLORER ---
st.subheader("🔍 Explore Any Individual Question or Variable")
selected_col = st.selectbox("Select Variable:", explorable_cols, key="variable_explorer_select")
counts = df[selected_col].value_counts().reset_index()
counts.columns = ["Response", "Students"]
fig_exp = px.bar(counts, x="Response", y="Students", text="Students", color="Response", title=selected_col)
fig_exp.update_traces(textposition="outside")
fig_exp.update_layout(showlegend=False, xaxis_title="", yaxis_range=[0, counts["Students"].max() * 1.2])
st.plotly_chart(fig_exp, use_container_width=True, config=plotly_config, key="variable_explorer_chart")

st.divider()

# --- 6. CROSS-COHORT COMPARISON (N=17 vs N=705) ---
st.subheader("⚖️ Cross-Cohort Validation: Primary Survey (N=17) vs. Benchmark (N=705)")
p_tier = df_primary["Distraction_Risk_Tier"].astype(str)
b_tier = df_benchmark["Distraction_Risk_Tier"].astype(str)

tier_comp_plot = pd.DataFrame({
    "Risk Tier": ["Low", "Moderate", "High"] * 2,
    "Cohort": ["Primary Survey (N=17)"] * 3 + ["Global Benchmark (N=705)"] * 3,
    "Percentage (%)": [
        round(p_tier.str.startswith("Low").mean() * 100, 1),
        round(p_tier.str.startswith("Moderate").mean() * 100, 1),
        round(p_tier.str.startswith("High").mean() * 100, 1),
        round(b_tier.str.startswith("Low").mean() * 100, 1),
        round(b_tier.str.startswith("Moderate").mean() * 100, 1),
        round(b_tier.str.startswith("High").mean() * 100, 1),
    ]
})
fig_comp = px.bar(
    tier_comp_plot, x="Risk Tier", y="Percentage (%)", color="Cohort", barmode="group", text="Percentage (%)"
)
fig_comp.update_traces(textposition="outside")
fig_comp.update_layout(yaxis_range=[0, 75])
st.plotly_chart(fig_comp, use_container_width=True, config=plotly_config, key="cross_cohort_comp_chart")