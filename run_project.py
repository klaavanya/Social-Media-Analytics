
import subprocess
import sys
from pathlib import Path

# Project folder
PROJECT_DIR = Path(__file__).resolve().parent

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
    # Generate primary survey analysis
    run_script("main.py")

    # Generate benchmark analysis
    run_script("benchmark_analysis.py")

    # Launch Streamlit dashboard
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
