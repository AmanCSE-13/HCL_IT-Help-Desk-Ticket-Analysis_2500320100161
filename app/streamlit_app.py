from pathlib import Path

import streamlit as st
import pandas as pd

# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_FILE = BASE_DIR / "data" / "clean" / "cleaned_issues.csv"

# --------------------------------------------------
# 2. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="IT Help Desk Analytics",
    page_icon="🎫",
    layout="wide"
)

st.title("IT Help Desk Analytics Dashboard")
st.caption("Ticket Management and SLA Performance Analysis")

# --------------------------------------------------
# 3. LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():
    return pd.read_csv(DATA_FILE)


try:
    df = load_data()

except FileNotFoundError:
    st.error(
        "Cleaned dataset not found. "
        "Please run: python src/clean_data.py"
    )
    st.stop()

if df.empty:
    st.warning("The dataset is empty.")
    st.stop()


# Validate required columns
required_columns = [
    "id",
    "issue_proj",
    "issue_type",
    "issue_priority",
    "issue_assignee",
    "resolution_time_hours",
    "sla_status",
    "is_reopened"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:
    st.error(
        f"Required columns are missing: {missing_columns}"
    )
    st.stop()


# --------------------------------------------------
# 4. SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.header("Dashboard Filters")

priorities = (
    ["All"]
    + sorted(df["issue_priority"].dropna().unique().tolist())
)

selected_priority = st.sidebar.selectbox(
    "Select Priority",
    priorities
)

sla_statuses = (
    ["All"]
    + sorted(df["sla_status"].dropna().unique().tolist())
)

selected_sla = st.sidebar.selectbox(
    "Select SLA Status",
    sla_statuses
)


# --------------------------------------------------
# 5. APPLY PRIORITY FILTER
# --------------------------------------------------

priority_filtered = df.copy()

if selected_priority != "All":
    priority_filtered = priority_filtered[
        priority_filtered["issue_priority"] == selected_priority
    ]


# --------------------------------------------------
# 6. APPLY SLA FILTER FOR CHARTS AND TABLE
# --------------------------------------------------

filtered = priority_filtered.copy()

if selected_sla != "All":
    filtered = filtered[
        filtered["sla_status"] == selected_sla
    ]


# --------------------------------------------------
# 7. KPI CALCULATIONS
# --------------------------------------------------

# KPIs use priority-filtered records.
# SLA Status filter does not change these KPIs.

total_tickets = len(priority_filtered)

sla_compliance = (
    (
        priority_filtered["sla_status"] == "Met SLA"
    ).sum() / total_tickets * 100
    if total_tickets else 0
)

median_resolution = (
    priority_filtered["resolution_time_hours"].median()
)

reopen_rate = (
    priority_filtered["is_reopened"].mean() * 100
    if total_tickets else 0
)


# --------------------------------------------------
# 8. DISPLAY KPI CARDS
# --------------------------------------------------

st.subheader("Key Performance Indicators")

st.caption(
    "KPIs respond to the selected Priority filter. "
    "The SLA Status filter applies only to charts and ticket records."
)

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Tickets",
    f"{total_tickets:,}"
)

c2.metric(
    "SLA Compliance",
    f"{sla_compliance:.2f}%"
)

c3.metric(
    "Median Resolution",
    (
        f"{median_resolution:.2f} hrs"
        if pd.notna(median_resolution)
        else "N/A"
    )
)

c4.metric(
    "Reopen Rate",
    f"{reopen_rate:.2f}%"
)

st.divider()


# --------------------------------------------------
# 9. SLA STATUS DISTRIBUTION
# --------------------------------------------------

st.subheader("SLA Status Distribution")

if filtered.empty:
    st.info("No tickets match the selected filters.")

else:
    sla_counts = (
        filtered["sla_status"]
        .value_counts()
        .rename_axis("SLA Status")
        .reset_index(name="Tickets")
    )

    st.bar_chart(
        sla_counts.set_index("SLA Status")
    )


# --------------------------------------------------
# 10. TICKETS BY PRIORITY
# --------------------------------------------------

st.subheader("Tickets by Priority")

if not filtered.empty:

    priority_counts = (
        filtered["issue_priority"]
        .value_counts()
        .rename_axis("Priority")
        .reset_index(name="Tickets")
    )

    st.bar_chart(
        priority_counts.set_index("Priority")
    )


# --------------------------------------------------
# 11. TOP 10 PROJECTS
# --------------------------------------------------

st.subheader("Top 10 Projects by Ticket Volume")

if not filtered.empty:

    project_counts = (
        filtered["issue_proj"]
        .value_counts()
        .head(10)
    )

    st.bar_chart(project_counts)


# --------------------------------------------------
# 12. TICKET DETAILS
# --------------------------------------------------

st.subheader("Ticket Details")

if not filtered.empty:

    display_columns = [
        "id",
        "issue_proj",
        "issue_type",
        "issue_priority",
        "issue_assignee",
        "resolution_time_hours",
        "sla_status"
    ]

    st.dataframe(
        filtered[display_columns].head(100),
        use_container_width=True
    )

    # Download filtered records
    csv_data = filtered.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Filtered Tickets CSV",
        data=csv_data,
        file_name="filtered_helpdesk_tickets.csv",
        mime="text/csv"
    )

else:
    st.info("No ticket records available for the selected filters.")


# --------------------------------------------------
# 13. FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "IT Help Desk Ticket Analysis | "
    "Python, Pandas and Streamlit"
)