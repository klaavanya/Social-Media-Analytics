# Social Media Analytics: Exploring the Impact of Social Media on Students' Academic Productivity

## Project Overview

Social Media Analytics is a Python-based data analysis project that explores the relationship between students' social media usage habits and their academic productivity.

The project combines two datasets to examine usage patterns, academic distractions, study habits, sleep patterns, and other factors associated with social media usage.

It includes data preprocessing, exploratory data analysis, statistical visualizations, and an interactive dashboard developed using Streamlit.

### Datasets

The project uses two datasets:

| Dataset | Records | Description |
|---|---:|---|
| Student Survey Dataset | 17 | Anonymized responses collected through a student survey |
| Benchmark Dataset | 705 | Student records from a publicly available Kaggle dataset |

## Project Objectives

- Clean and preprocess datasets for accurate analysis.
- Identify patterns in students' social media usage.
- Explore the relationship between social media habits and academic productivity.
- Examine distraction levels, study habits, and sleep patterns.
- Compare findings from the survey and benchmark datasets.
- Communicate analytical results through visualizations and an interactive dashboard.

## Technologies and Tools

| Technology | Purpose |
|---|---|
| Python | Data analysis and project development |
| Pandas | Data manipulation and preprocessing |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualizations |
| Plotly | Interactive visualizations |
| Streamlit | Interactive dashboard development |
| Microsoft Excel | Dataset preparation and inspection |
| Visual Studio Code | Development environment |
| Git and GitHub | Version control and project hosting |

## Project Structure

```text
Social Media Analytics/
│
├── charts/
│   └── Generated visualizations
│
├── data/
│   ├── Social Media Analytics  Anonymized.xlsx
│   └── Students Social Media Addiction.csv
│
├── outputs/
│   └── Generated analysis reports
│
├── main.py
├── benchmark_analysis.py
├── dashboard.py
├── app.py
├── run_project.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Data Analysis Methodology

The project follows these major stages:

1. **Data Collection:** Obtaining student survey responses and a benchmark dataset.
2. **Data Cleaning:** Handling missing values, removing duplicate records, and preparing the datasets.
3. **Exploratory Data Analysis:** Examining social media usage patterns and response distributions.
4. **Data Analysis:** Exploring distraction habits, academic productivity, sleep patterns, and related factors.
5. **Data Visualization:** Creating charts and visual summaries to communicate patterns.
6. **Dashboard Development:** Integrating the analysis into an interactive Streamlit dashboard.

## Dashboard Features

The project includes an interactive dashboard with the following features:

- Overview of both datasets.
- Original student survey analysis.
- Benchmark dataset analysis.
- Social media platform analysis.
- Academic impact analysis.
- Addiction and distraction analysis.
- Sleep pattern analysis.
- Correlation analysis.
- Downloadable analysis reports.
- Interactive charts and visualizations.

## Visualizations

The survey analysis generates nine visualizations covering:

- Daily Instagram usage.
- Reels-related distractions.
- Postponed assignments.
- Late-night scrolling habits.
- Perceived productivity improvements.
- Overall survey response distribution.
- Distraction risk categories.
- Common distraction behaviors.
- Daily Instagram usage versus distraction scores.

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git
- Visual Studio Code (recommended)

### 1. Clone the Repository

```bash
git clone https://github.com/klaavanya/Social-Media-Analytics.git
```

### 2. Navigate to the Project Folder

```bash
cd Social-Media-Analytics
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## How to Run the Project

Run the following command from the project directory:

```bash
python run_project.py
```

The launcher automatically:

1. Checks whether the survey dataset is available.
2. Runs the survey analysis when the dataset is present.
3. Runs the benchmark dataset analysis.
4. Generates the required charts and processed outputs.
5. Launches the Streamlit dashboard.

Once the application starts, open:

```text
http://localhost:8501
```

**Note:** Full Analysis Mode requires both input datasets. If the survey dataset is unavailable, the project can still run in Public Analysis Mode using the benchmark dataset.

## Key Project Highlights

- Integrated two datasets containing 17 survey responses and 705 benchmark records.
- Developed separate analysis workflows for the two datasets.
- Generated nine survey visualizations.
- Created an interactive dashboard using Streamlit.
- Automated project execution through a single Python script.
- Organized the project into reusable Python modules.

## Important Notes

- Both input datasets must be available in the `data/` directory for Full Analysis Mode.
- Generated charts and reports are stored in the `charts/` and `outputs/` directories.
- Personal and identifiable student information should not be published.
- The survey contains a limited sample of 17 responses. Its findings should not be generalized to the wider student population.

## Author

**Laavanya K**

GitHub: https://github.com/klaavanya

## Disclaimer

This project is developed for academic and learning purposes. The analysis explores patterns and associations within the available datasets. It does not establish causal relationships or provide clinical diagnoses.
