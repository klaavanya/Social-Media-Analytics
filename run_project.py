
import subprocess
import sys
from pathlib import Path

# ==================================================
# 1. PROJECT PATH
# ==================================================

PROJECT_DIR = Path(__file__).resolve().parent

# Use the anonymized survey dataset.
SURVEY_FILE = (
    PROJECT_DIR
    / "data"
    / "Social Media Analytics  Anonymized.xlsx"
)


# ==================================================
# 2. FUNCTION TO RUN PYTHON SCRIPTS
# ==================================================

def run_script(script_name):

    script_path = PROJECT_DIR / script_name

    if not script_path.exists():
        raise FileNotFoundError(
            f"Required file not found: {script_path}"
        )

    print(f"\nRunning {script_name}...")

    subprocess.run(
        [sys.executable, str(script_path)],
        cwd=PROJECT_DIR,
        check=True
    )

    print(f"\n{script_name} completed successfully!")


# ==================================================
# 3. MAIN PROJECT EXECUTION
# ==================================================

try:

    print("\n" + "=" * 55)
    print("SOCIAL MEDIA ANALYTICS PROJECT")
    print("=" * 55)

    # Check survey dataset availability.
    if SURVEY_FILE.exists():

        print("\nFull Analysis Mode: Survey dataset found.")
        print("Original Survey Responses: 17")

        run_script("main.py")

    else:

        print("\nPublic Analysis Mode: Survey dataset not found.")
        print("Skipping original survey analysis.")

    # Always run Kaggle benchmark analysis.
    print("\nKaggle Dataset Analysis:")

    run_script("benchmark_analysis.py")

    # Launch dashboard.
    dashboard_path = PROJECT_DIR / "dashboard.py"

    if not dashboard_path.exists():
        raise FileNotFoundError(
            f"Dashboard file not found: {dashboard_path}"
        )

    print("\n" + "=" * 55)
    print("Starting Social Media Analytics Dashboard...")
    print("=" * 55)

    subprocess.run(
        [
            sys.executable,
            "-m",
            "streamlit",
            "run",
            str(dashboard_path)
        ],
        cwd=PROJECT_DIR,
        check=True
    )


except subprocess.CalledProcessError as error:

    print(f"\nProject stopped because a script failed.")
    print("Failed command:", error.cmd)
    sys.exit(1)


except FileNotFoundError as error:

    print("\nRequired project file is missing:")
    print(error)
    sys.exit(1)


except KeyboardInterrupt:

    print("\nProject stopped by user.")
