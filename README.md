# Social Media Analytics: Exploring the Impact of Social Media on Students' Academic Productivity

## Overview

This project explores the relationship between social media usage habits and students' academic productivity using Python-based data analysis and interactive visualizations.

It uses two datasets:
- **Student Survey Dataset:** 17 responses collected through a student survey.
- **Benchmark Dataset:** 705 student records used for broader comparative analysis.

The project examines usage patterns, academic impact, sleep habits, distraction levels, and other factors related to social media usage.

## Project Objectives

- Clean and prepare datasets for analysis.
- Explore social media usage patterns.
- Examine relationships between usage habits and academic productivity.
- Compare findings across two datasets.
- Present insights through interactive charts and a Streamlit dashboard.

## Technologies Used

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Plotly
- Streamlit
- Excel
- Visual Studio Code

## Project Structure

```text
Social Media Analytics/
│
├── charts/
├── data/
├── outputs/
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

## Installation

1. Download or clone this repository.
2. Open the project folder in VS Code.
3. Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

4. Install the required packages:

```powershell
pip install -r requirements.txt
```

## How to Run

Run the complete project using one command:

```powershell
python run_project.py
```

This automatically:
1. Runs the student survey analysis.
2. Runs the benchmark dataset analysis.
3. Generates charts and processed outputs.
4. Launches the Streamlit dashboard.

The dashboard can be opened at:

`http://localhost:8501`

## Dashboard Features

- Two-dataset selection.
- Interactive data visualizations.
- Student social media usage patterns.
- Academic productivity and distraction analysis.
- Sleep and usage pattern comparisons.
- Downloadable analysis outputs.

## Important Notes

- The project requires the input datasets inside the `data/` folder.
- Keep personal information and identifiable student records private.
- Generated charts and reports are saved in the `charts/` and `outputs/` folders.
- The survey findings are based on a small sample and should not be generalized to all students.

## Author

Laavanya K

## Disclaimer

This project is developed for academic and learning purposes. The analysis explores associations in the available datasets and does not establish causation or provide clinical assessments.