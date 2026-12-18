"""Module 7. Build an Evidently drift report for tenure.

Synthetic data. Each window holds 100 requests with only two tenure values, so
look at the distributions before you trust the drift flag.

Usage:
    python -m reference.drift
"""

import pandas as pd
from evidently import Report
from evidently.presets import DataDriftPreset

WINDOW_SIZE = 100
REFERENCE_LONG_TENURE = 10
TODAY_LONG_TENURE = 55
REPORT_PATH = "c17-drift.html"


def window(long_tenure: int) -> pd.DataFrame:
    """Return one window in which ``long_tenure`` requests carry 61 and the rest 2."""
    values = [61] * long_tenure + [2] * (WINDOW_SIZE - long_tenure)
    return pd.DataFrame({"tenure_months": values})


def main() -> None:
    report = Report([DataDriftPreset()])
    result = report.run(
        reference_data=window(REFERENCE_LONG_TENURE),
        current_data=window(TODAY_LONG_TENURE),
    )
    result.save_html(REPORT_PATH)
    print(f"Saved {REPORT_PATH}. Open it in a browser and find tenure_months.")


if __name__ == "__main__":
    main()
