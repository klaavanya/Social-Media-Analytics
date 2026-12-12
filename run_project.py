
import subprocess
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent

SURVEY_FILE = PROJECT_DIR / "data" / "Social Media Analytics Public.xlsx"


def run_script(script_name):
    script_path = PROJECT_DIR / script_name

    print(f"\nRunning {script_name}...")

    subprocess.run(
        [sys.executable, str(script_path)],
        cwd=PROJECT_DIR,
        check=True
    )

    print(f"{script_name} completed successfully!")


try:
    # Run survey analysis only if the private Excel file exists
    if SURVEY_FILE.exists():
        print("\nFull Analysis Mode: Survey dataset found.")
        run_script("main.py")
    else:
        print("\nPublic Analysis Mode: Survey dataset not found.")
        print("Skipping original survey analysis.")

    # Always run Kaggle benchmark analysis
    run_script("benchmark_analysis.py")

    # Launch dashboard
    print("\nStarting Social Media Analytics Dashboard...")

    subprocess.run(
        [
            sys.executable,
            "-m",
            "streamlit",
            "run",
            str(PROJECT_DIR / "dashboard.py")
        ],
        cwd=PROJECT_DIR,
        check=True
    )

except subprocess.CalledProcessError as error:
    print(f"\nProject stopped because {error.cmd} failed.")
    sys.exit(1)

except KeyboardInterrupt:
    print("\nProject stopped by user.")
