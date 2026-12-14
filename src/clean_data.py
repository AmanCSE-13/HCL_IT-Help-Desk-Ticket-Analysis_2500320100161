
from pathlib import Path

import numpy as np
import pandas as pd


# Project root directory
BASE_DIR = Path(__file__).resolve().parents[1]

RAW_FILE = BASE_DIR / "data" / "raw" / "issues.csv"
CLEAN_DIR = BASE_DIR / "data" / "clean"
OUTPUT_FILE = CLEAN_DIR / "cleaned_issues.csv"


def clean_helpdesk_data():

    # 1. Load raw dataset
    if not RAW_FILE.exists():
        raise FileNotFoundError(f"Raw dataset not found: {RAW_FILE}")

    df = pd.read_csv(RAW_FILE)

    initial_rows = len(df)

    # 2. Remove duplicate ticket IDs
    df = df.drop_duplicates(subset=["id"]).copy()

    # 3. Convert ID and count columns
    df["id"] = pd.to_numeric(df["id"], errors="raise").astype("int64")
    df["issue_num"] = pd.to_numeric(
        df["issue_num"], errors="raise"
    ).astype("int64")

    df["issue_contr_count"] = (
        pd.to_numeric(df["issue_contr_count"], errors="coerce")
        .fillna(0)
        .astype("int64")
    )

    # 4. Convert date columns to UTC datetime
    date_cols = [
        "started",
        "ended",
        "issue_created",
        "issue_resolution_date",
        "last_change_date"
    ]

    for col in date_cols:
        df[col] = pd.to_datetime(
            df[col],
            format="mixed",
            errors="coerce",
            utc=True
        )

    # 5. Handle missing text values
    df["issue_assignee"] = (
        df["issue_assignee"]
        .fillna("Unassigned")
        .astype(str)
        .str.strip()
        .replace("", "Unassigned")
    )

    df["issue_resolution"] = (
        df["issue_resolution"]
        .fillna("Unresolved")
        .astype(str)
        .str.strip()
        .replace("", "Unresolved")
    )

    # 6. Standardize categorical columns
    df["issue_status"] = df["issue_status"].str.strip().str.lower()
    df["issue_priority"] = df["issue_priority"].str.strip().str.title()
    df["issue_type"] = df["issue_type"].str.strip().str.title()

    # 7. Create assignment indicator
    df["is_assigned"] = np.where(
        df["issue_assignee"] == "Unassigned", 0, 1
    )

    # 8. Clean workflow duration columns
    wf_cols = [
        col for col in df.columns
        if col.startswith("wf_") and col != "wf_total_time"
    ]

    for col in wf_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

        # Negative workflow durations are invalid
        df.loc[df[col] < 0, col] = np.nan

    # Project assumption: missing workflow duration = 0
    df[wf_cols] = df[wf_cols].fillna(0.0)

    # 9. Calculate resolution time in hours
    df["resolution_time_hours"] = (
        df["issue_resolution_date"] - df["issue_created"]
    ).dt.total_seconds() / 3600.0

    # Invalid negative resolution durations
    df.loc[df["resolution_time_hours"] < 0, "resolution_time_hours"] = np.nan

    # 10. Define project-level SLA assumptions
    sla_map = {
        "Blocker": 4.0,
        "Critical": 4.0,
        "Highest": 4.0,
        "High": 24.0,
        "Medium": 48.0,
        "Low": 72.0,
        "Lowest": 96.0
    }

    # Unknown priorities use the documented 48-hour default
    df["sla_target_hours"] = (
        df["issue_priority"].map(sla_map).fillna(48.0)
    )

    # 11. Classify SLA status
    df["sla_status"] = np.select(
        [
            df["resolution_time_hours"].isna(),
            df["resolution_time_hours"] <= df["sla_target_hours"],
            df["resolution_time_hours"] > df["sla_target_hours"]
        ],
        [
            "Pending",
            "Met SLA",
            "Breached SLA"
        ],
        default="Pending"
    )

    # 12. Identify reopened tickets
    df["is_reopened"] = np.where(
        df["wfe_reopened"] > 0, 1, 0
    )

    # 13. Create date-based analysis columns
    created_naive = df["issue_created"].dt.tz_localize(None)

    df["created_year"] = created_naive.dt.year
    df["created_month"] = created_naive.dt.to_period("M").astype(str)
    df["created_day_of_week"] = created_naive.dt.day_name()

    # 14. Save cleaned dataset
    CLEAN_DIR.mkdir(parents=True, exist_ok=True)

    df.to_csv(OUTPUT_FILE, index=False)

    # 15. Print validation summary
    print("\nDATA CLEANING COMPLETED")
    print("-----------------------")
    print("Original rows:", initial_rows)
    print("Cleaned rows:", len(df))
    print("Duplicate IDs removed:", initial_rows - len(df))
    print("Unique ticket IDs:", df["id"].nunique())
    print("\nSLA Status:")
    print(df["sla_status"].value_counts(dropna=False))
    print("\nMissing resolution dates:", df["resolution_time_hours"].isna().sum())
    print("\nOutput saved at:", OUTPUT_FILE)


if __name__ == "__main__":
    clean_helpdesk_data()
