"""Build Theatre Access Match outputs."""

from pathlib import Path

import pandas as pd

from validate_access_data import validate_inputs
from match_events import build_customer_event_matches
from write_outputs import (
    build_access_requirements_summary,
    build_programme_accessibility_matrix,
    build_possible_barriers,
    write_csv_outputs,
    write_excel_report,
    write_markdown_summary,
)

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
OUTPUT_DIR = ROOT / "outputs"


def main():
    """Run the full matching workflow."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    customers = pd.read_csv(DATA_DIR / "customers_example.csv")
    programme = pd.read_csv(DATA_DIR / "programme_example.csv")

    validate_inputs(customers, programme)

    matches = build_customer_event_matches(customers, programme)
    requirements = build_access_requirements_summary(customers)
    matrix = build_programme_accessibility_matrix(programme)
    barriers = build_possible_barriers(matches)

    write_csv_outputs(matches, requirements, matrix, barriers, OUTPUT_DIR)
    write_excel_report(matches, requirements, matrix, barriers, OUTPUT_DIR)
    write_markdown_summary(matches, requirements, barriers, OUTPUT_DIR)

    print("Theatre Access Match outputs created.")
    print(f"Output folder: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
