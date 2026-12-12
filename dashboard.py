from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Social Media Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# 2. HIDE TOP-RIGHT TOOLBAR AND DEPLOY BUTTON
# ==================================================

st.markdown(
    """
    <style>
    [data-testid="stToolbar"] {
        display: none;
    }

    [data-testid="stAppDeployButton"] {
        display: none;
    }
    </style>
    """,
    unsafe_allow_html=True
)

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"

SURVEY_FILE = OUTPUT_DIR / "cleaned_survey_data.csv"
KAGGLE_FILE = OUTPUT_DIR / "cleaned_benchmark_data.csv"

SURVEY_REPORT = OUTPUT_DIR / "Instagram_Academic_Impact_Report.xlsx"
KAGGLE_REPORT = OUTPUT_DIR / "Benchmark_Social_Media_Report.xlsx"

PLOT_CONFIG = {
    "displayModeBar": False,
    "displaylogo": False
}


# ==================================================
# 3. LOAD DATASETS
# ==================================================

@st.cache_data
def load_data(file_path):
    return pd.read_csv(file_path)


def check_file(file_path):
    return file_path.exists()


# ==================================================
# 4. SIDEBAR TITLE AND THEME SELECTION
# ==================================================

st.sidebar.title("📊 Social Media Analytics")
st.sidebar.caption("Student Social Media Behaviour Study")

theme = st.sidebar.radio(
    "Choose Theme",
    ["Light", "Dark"],
    horizontal=True
)


# ==================================================
# 5. APPLY SELECTED THEME
# ==================================================

if theme == "Dark":

    st.markdown(
        """
        <style>
        [data-testid="stAppViewContainer"] {
            background-color: #0E1117;
            color: #FFFFFF;
        }

        [data-testid="stSidebar"] {
            background-color: #161B22;
        }

        [data-testid="stHeader"] {
            background-color: #0E1117;
        }

        [data-testid="stAppViewContainer"] .stMarkdown,
        [data-testid="stAppViewContainer"] label,
        [data-testid="stAppViewContainer"] p {
            color: #FFFFFF;
        }

        [data-testid="stMetricLabel"],
        [data-testid="stMetricValue"] {
            color: #FFFFFF;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

else:

    st.markdown(
        """
        <style>
        [data-testid="stAppViewContainer"] {
            background-color: #FFFFFF;
            color: #262730;
        }

        [data-testid="stSidebar"] {
            background-color: #F0F2F6;
        }

        [data-testid="stHeader"] {
            background-color: #FFFFFF;
        }

        [data-testid="stAppViewContainer"] .stMarkdown,
        [data-testid="stAppViewContainer"] label,
        [data-testid="stAppViewContainer"] p {
            color: #262730;
        }

        [data-testid="stMetricLabel"],
        [data-testid="stMetricValue"] {
            color: #262730;
        }
        </style>
        """,
        unsafe_allow_html=True
    )


# ==================================================
# 6. CHECK AND LOAD DATASETS
# ==================================================

survey_available = check_file(SURVEY_FILE)
kaggle_available = check_file(KAGGLE_FILE)

if not kaggle_available:

    st.error("Kaggle dataset is missing.")

    st.write("Please run:")
    st.code("python benchmark_analysis.py")

    st.stop()

kaggle_df = load_data(KAGGLE_FILE)

survey_df = None

if survey_available:
    survey_df = load_data(SURVEY_FILE)


# ==================================================
# 7. SIDEBAR NAVIGATION
# ==================================================

st.sidebar.divider()

pages = ["Overview"]

if survey_available:
    pages.append("Original Survey Analysis")

pages.extend([
    "Kaggle Dataset Analysis",
    "Platform Analysis",
    "Academic Impact",
    "Addiction & Distraction",
    "Sleep Analysis",
    "Correlation Analysis",
    "Download Reports"
])

page = st.sidebar.radio(
    "Navigation",
    pages
)

st.sidebar.divider()

if survey_available:

    st.sidebar.success("Both datasets loaded successfully")

    st.sidebar.write(
        f"Original Survey: {len(survey_df)} records"
    )

else:

    st.sidebar.success("Kaggle dataset loaded successfully")

    st.sidebar.info(
        "Original survey dataset is not available."
    )

st.sidebar.write(
    f"Kaggle Dataset: {len(kaggle_df)} records"
)


# ==================================================
# 8. HELPER FUNCTIONS
# ==================================================

def metric_card(label, value, help_text=None):

    st.metric(
        label=label,
        value=value,
        help=help_text
    )


def show_chart(fig):

    if theme == "Dark":

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#0E1117",
            plot_bgcolor="#161B22",
            font_color="#FFFFFF"
        )

    else:

        fig.update_layout(
            template="plotly_white",
            paper_bgcolor="#FFFFFF",
            plot_bgcolor="#FFFFFF",
            font_color="#262730"
        )

    st.plotly_chart(
        fig,
        width="stretch",
        config=PLOT_CONFIG
    )


# ==================================================
# 9. OVERVIEW
# ==================================================

if page == "Overview":

    st.title("📊 Social Media Analytics Dashboard")

    st.markdown(
        "Explore student social media behaviour, "
        "academic productivity, addiction scores and usage patterns."
    )

    st.divider()

    st.subheader("Dataset Overview")

    col1, col2, col3 = st.columns(3)

    with col1:

        if survey_available:

            metric_card(
                "Original Survey Responses",
                len(survey_df)
            )

        else:

            metric_card(
                "Original Survey Responses",
                "Not Available"
            )

    with col2:

        metric_card(
            "Kaggle Dataset Records",
            len(kaggle_df)
        )

    with col3:

        dataset_count = 2 if survey_available else 1

        metric_card(
            "Datasets Available",
            dataset_count
        )

    # Original Survey Statistics

    if survey_available:

        st.divider()

        st.subheader("Original Student Survey")

        col1, col2, col3 = st.columns(3)

        with col1:

            metric_card(
                "Average Distraction Score",
                round(
                    survey_df["Distraction_Habit_Score"].mean(),
                    2
                )
            )

        with col2:

            metric_card(
                "Highest Distraction Score",
                survey_df["Distraction_Habit_Score"].max()
            )

        with col3:

            high_count = (
                survey_df["Distraction_Risk_Tier"]
                .astype(str)
                .str.contains("High", case=False, na=False)
            ).sum()

            metric_card(
                "High Distraction Students",
                high_count
            )

    # Kaggle Statistics

    st.divider()

    st.subheader("Kaggle Dataset Statistics")

    col1, col2, col3 = st.columns(3)

    with col1:

        metric_card(
            "Average Daily Usage",
            f"{kaggle_df['Avg_Daily_Usage_Hours'].mean():.2f} hrs"
        )

    with col2:

        metric_card(
            "Average Addiction Score",
            round(kaggle_df["Addicted_Score"].mean(), 2)
        )

    with col3:

        metric_card(
            "Average Sleep",
            f"{kaggle_df['Sleep_Hours_Per_Night'].mean():.2f} hrs"
        )

    st.divider()

    st.subheader("Social Media Platform Distribution")

    platform_counts = (
        kaggle_df["Most_Used_Platform"]
        .value_counts()
        .reset_index()
    )

    platform_counts.columns = ["Platform", "Students"]

    fig = px.pie(
        platform_counts,
        names="Platform",
        values="Students",
        hole=0.45,
        title="Most Used Social Media Platforms"
    )

    show_chart(fig)

    if survey_available:

        st.info(
            "The two datasets are displayed separately because "
            "they use different survey questions and measurement methods."
        )

    else:

        st.info(
            "This dashboard is displaying the Kaggle dataset. "
            "Original survey analysis is unavailable in this version."
        )


# ==================================================
# 10. ORIGINAL SURVEY ANALYSIS
# ==================================================

elif page == "Original Survey Analysis":

    st.title("📝 Original Student Survey Analysis")

    st.write(
        "Analysis of Instagram usage and academic productivity."
    )

    st.metric(
        "Total Valid Responses",
        len(survey_df)
    )

    risk_counts = (
        survey_df["Distraction_Risk_Tier"]
        .value_counts()
        .reset_index()
    )

    risk_counts.columns = ["Risk Level", "Students"]

    fig = px.bar(
        risk_counts,
        x="Risk Level",
        y="Students",
        color="Risk Level",
        title="Student Distraction Risk Distribution",
        text="Students"
    )

    show_chart(fig)

    question_cols = [
        col for col in survey_df.columns
        if col not in [
            "Student_ID",
            "Timestamp",
            "Distraction_Habit_Score",
            "Distraction_Risk_Tier"
        ]
    ]

    if question_cols:

        selected_question = st.selectbox(
            "Select a survey question",
            question_cols
        )

        response_counts = (
            survey_df[selected_question]
            .fillna("No Response")
            .value_counts()
            .reset_index()
        )

        response_counts.columns = ["Response", "Students"]

        fig = px.bar(
            response_counts,
            x="Response",
            y="Students",
            color="Response",
            text="Students",
            title="Student Responses"
        )

        show_chart(fig)

    st.subheader("Survey Data")

    st.dataframe(
        survey_df.drop(columns=["Timestamp"], errors="ignore"),
        width="stretch"
    )


# ==================================================
# 11. KAGGLE DATASET ANALYSIS
# ==================================================

elif page == "Kaggle Dataset Analysis":

    st.title("📚 Kaggle Student Social Media Analysis")

    st.write(
        "Explore social media usage, addiction, sleep "
        "and student behaviour."
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        metric_card("Total Records", len(kaggle_df))

    with col2:

        metric_card(
            "Average Usage",
            f"{kaggle_df['Avg_Daily_Usage_Hours'].mean():.2f} hrs"
        )

    with col3:

        metric_card(
            "Average Addiction Score",
            round(kaggle_df["Addicted_Score"].mean(), 2)
        )

    with col4:

        metric_card(
            "Average Sleep",
            f"{kaggle_df['Sleep_Hours_Per_Night'].mean():.2f} hrs"
        )

    st.divider()

    st.subheader("Dataset Filters")

    country_options = sorted(
        kaggle_df["Country"].dropna().astype(str).unique()
    )

    selected_country = st.selectbox(
        "Select Country",
        ["All Countries"] + country_options
    )

    filtered_df = kaggle_df.copy()

    if selected_country != "All Countries":

        filtered_df = filtered_df[
            filtered_df["Country"].astype(str)
            == selected_country
        ]

    st.write(
        f"Showing {len(filtered_df)} records"
    )

    col1, col2 = st.columns(2)

    with col1:

        fig = px.histogram(
            filtered_df,
            x="Avg_Daily_Usage_Hours",
            nbins=15,
            title="Daily Social Media Usage"
        )

        show_chart(fig)

    with col2:

        fig = px.histogram(
            filtered_df,
            x="Addicted_Score",
            nbins=10,
            title="Addiction Score Distribution"
        )

        show_chart(fig)

    st.subheader("Distraction Risk Distribution")

    risk_counts = (
        filtered_df["Distraction_Risk_Tier"]
        .value_counts()
        .reset_index()
    )

    risk_counts.columns = ["Risk Level", "Students"]

    fig = px.bar(
        risk_counts,
        x="Risk Level",
        y="Students",
        color="Risk Level",
        text="Students",
        title="Student Distraction Risk"
    )

    show_chart(fig)

    st.subheader("Dataset Records")

    st.dataframe(
        filtered_df,
        width="stretch"
    )


# ==================================================
# 12. PLATFORM ANALYSIS
# ==================================================

elif page == "Platform Analysis":

    st.title("📱 Social Media Platform Analysis")

    platform_counts = (
        kaggle_df["Most_Used_Platform"]
        .value_counts()
        .reset_index()
    )

    platform_counts.columns = ["Platform", "Students"]

    col1, col2 = st.columns(2)

    with col1:

        fig = px.bar(
            platform_counts,
            x="Platform",
            y="Students",
            color="Platform",
            text="Students",
            title="Most Popular Platforms"
        )

        show_chart(fig)

    with col2:

        fig = px.pie(
            platform_counts,
            names="Platform",
            values="Students",
            hole=0.4,
            title="Platform Share"
        )

        show_chart(fig)

    st.subheader("Average Usage by Platform")

    usage_by_platform = (
        kaggle_df.groupby("Most_Used_Platform")
        ["Avg_Daily_Usage_Hours"]
        .mean()
        .reset_index()
        .sort_values(
            "Avg_Daily_Usage_Hours",
            ascending=False
        )
    )

    fig = px.bar(
        usage_by_platform,
        x="Most_Used_Platform",
        y="Avg_Daily_Usage_Hours",
        color="Most_Used_Platform",
        title="Average Daily Usage by Platform"
    )

    show_chart(fig)


# ==================================================
# 13. ACADEMIC IMPACT
# ==================================================

elif page == "Academic Impact":

    st.title("🎓 Academic Performance Impact")

    impact_counts = (
        kaggle_df["Affects_Academic_Performance"]
        .value_counts()
        .reset_index()
    )

    impact_counts.columns = ["Impact", "Students"]

    col1, col2 = st.columns(2)

    with col1:

        fig = px.pie(
            impact_counts,
            names="Impact",
            values="Students",
            hole=0.4,
            title="Reported Academic Impact"
        )

        show_chart(fig)

    with col2:

        fig = px.bar(
            impact_counts,
            x="Impact",
            y="Students",
            color="Impact",
            text="Students",
            title="Academic Impact Distribution"
        )

        show_chart(fig)

    st.subheader("Usage Hours vs Academic Impact")

    fig = px.box(
        kaggle_df,
        x="Affects_Academic_Performance",
        y="Avg_Daily_Usage_Hours",
        color="Affects_Academic_Performance",
        title="Daily Usage Hours by Reported Academic Impact"
    )

    show_chart(fig)


# ==================================================
# 14. ADDICTION AND DISTRACTION
# ==================================================

elif page == "Addiction & Distraction":

    st.title("⚠️ Addiction & Distraction Analysis")

    col1, col2 = st.columns(2)

    with col1:

        fig = px.histogram(
            kaggle_df,
            x="Addicted_Score",
            nbins=10,
            title="Addiction Score Distribution"
        )

        show_chart(fig)

    with col2:

        risk_counts = (
            kaggle_df["Distraction_Risk_Tier"]
            .value_counts()
            .reset_index()
        )

        risk_counts.columns = ["Risk Level", "Students"]

        fig = px.pie(
            risk_counts,
            names="Risk Level",
            values="Students",
            hole=0.4,
            title="Distraction Risk Levels"
        )

        show_chart(fig)

    st.subheader("Addiction Score by Academic Level")

    fig = px.box(
        kaggle_df,
        x="Academic_Level",
        y="Addicted_Score",
        color="Academic_Level",
        title="Addiction Score Across Academic Levels"
    )

    show_chart(fig)

    st.caption(
        "Risk categories are analytical groupings based on the "
        "dataset's addiction score thresholds. They are not "
        "clinical diagnoses."
    )


# ==================================================
# 15. SLEEP ANALYSIS
# ==================================================

elif page == "Sleep Analysis":

    st.title("🌙 Sleep and Social Media Usage")

    col1, col2 = st.columns(2)

    with col1:

        fig = px.scatter(
            kaggle_df,
            x="Sleep_Hours_Per_Night",
            y="Addicted_Score",
            color="Distraction_Risk_Tier",
            title="Sleep Hours vs Addiction Score",
            hover_data=["Most_Used_Platform"]
        )

        show_chart(fig)

    with col2:

        fig = px.scatter(
            kaggle_df,
            x="Sleep_Hours_Per_Night",
            y="Avg_Daily_Usage_Hours",
            color="Affects_Academic_Performance",
            title="Sleep Hours vs Daily Usage"
        )

        show_chart(fig)

    st.subheader("Average Sleep by Academic Level")

    sleep_data = (
        kaggle_df.groupby("Academic_Level")
        ["Sleep_Hours_Per_Night"]
        .mean()
        .reset_index()
    )

    fig = px.bar(
        sleep_data,
        x="Academic_Level",
        y="Sleep_Hours_Per_Night",
        color="Academic_Level",
        title="Average Sleep Hours by Academic Level"
    )

    show_chart(fig)


# ==================================================
# 16. CORRELATION ANALYSIS
# ==================================================

elif page == "Correlation Analysis":

    st.title("🔗 Correlation Analysis")

    numeric_df = kaggle_df.select_dtypes(
        include="number"
    )

    if numeric_df.shape[1] >= 2:

        correlation = numeric_df.corr()

        fig = px.imshow(
            correlation,
            text_auto=".2f",
            color_continuous_scale="RdBu_r",
            zmin=-1,
            zmax=1,
            title="Correlation Matrix of Numerical Variables"
        )

        show_chart(fig)

        st.subheader("Correlation Values")

        st.dataframe(
            correlation.round(3),
            width="stretch"
        )

        st.info(
            "Correlation shows statistical association, "
            "not proof of cause and effect."
        )

    else:

        st.warning(
            "Not enough numerical columns for correlation analysis."
        )


# ==================================================
# 17. DOWNLOAD REPORTS
# ==================================================

elif page == "Download Reports":

    st.title("📥 Download Analysis Reports")

    if survey_available:

        st.subheader("Original Survey Dataset")

        st.download_button(
            "Download Original Survey CSV",
            data=survey_df.to_csv(index=False).encode("utf-8"),
            file_name="cleaned_survey_data.csv",
            mime="text/csv"
        )

    st.subheader("Kaggle Dataset")

    st.download_button(
        "Download Kaggle Analysis CSV",
        data=kaggle_df.to_csv(index=False).encode("utf-8"),
        file_name="cleaned_benchmark_data.csv",
        mime="text/csv"
    )

    st.subheader("Excel Reports")

    if survey_available and SURVEY_REPORT.exists():

        st.download_button(
            "Download Original Survey Excel Report",
            data=SURVEY_REPORT.read_bytes(),
            file_name=SURVEY_REPORT.name,
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

    if KAGGLE_REPORT.exists():

        st.download_button(
            "Download Kaggle Excel Report",
            data=KAGGLE_REPORT.read_bytes(),
            file_name=KAGGLE_REPORT.name,
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

    st.success("Your reports are ready for download.")


# ==================================================
# 18. FOOTER
# ==================================================

st.sidebar.divider()

st.sidebar.caption(
    "Social Media Analytics | Python, Pandas, "
    "Streamlit and Plotly"
)