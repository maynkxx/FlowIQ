import subprocess
import sys
def run_step(step_name, script_path):
    """Run a pipeline step and handle errors cleanly."""

    print(f"\n🔹 Running: {step_name}")

    result = subprocess.run([sys.executable, script_path])

    if result.returncode != 0:
        print(f"Error in step: {step_name}")
        sys.exit(1)

    print(f"Completed: {step_name}")


def main():
    print("\nStarting Data Pipeline...\n")

    run_step("Generate Raw Data", "scripts/generate_data.py")
    run_step("Transform Data", "scripts/transform.py")
    run_step("Load to Parquet", "scripts/load.py")
    run_step("Run Analytics Queries", "scripts/query_data.py")

    print("\nPipeline executed successfully!")
if __name__ == "__main__":
    main()
