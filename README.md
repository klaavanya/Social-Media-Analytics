# Social Media Analytics: Impact of Instagram on Student Academic Productivity

## Overview
This project analyzes student survey responses ($N = 17$) to evaluate how daily Instagram scrolling habits, Reels consumption, and late-night usage affect academic productivity, assignment deadlines, and study focus.

## Project Structure
- `data/Social Media Analytics.xlsx` — Raw 15-question student survey dataset
- `main.py` — Data cleaning, anonymization, statistical aggregation, and 9-chart visualization pipeline
- `app.py` — Interactive Streamlit and Plotly web analytics dashboard
- `charts/` — Exported high-resolution PNG visualizations (Charts 1 through 9)
- `outputs/` — Anonymized CSV dataset (`cleaned_survey_data.csv`) and multi-sheet Excel report (`Instagram_Academic_Impact_Report.xlsx`)
- `requirements.txt` — Python package dependencies

## How to Run
1. **Activate the virtual environment:**
   ```powershell
   .\venv\Scripts\activate