# IT Help-Desk Ticket Analysis

## Project Overview

This project analyzes IT help-desk ticket records to understand ticket volume, priority distribution, resolution time, SLA performance, reopened tickets, and workflow patterns.

The project uses Python for data cleaning and analysis, SQLite for database storage, SQL for querying, and Streamlit, Power BI, and Excel for presenting analytical results.

The analysis is based on the Help Desk Tickets dataset from Mendeley Data, Version 3.

## Project Objectives

- Clean and preprocess the raw help-desk ticket dataset.
- Calculate ticket resolution time using available timestamps.
- Analyze tickets by priority, issue type, and project.
- Evaluate SLA performance using documented priority-based assumptions.
- Identify reopened, pending, and unassigned tickets.
- Store cleaned records in an SQLite database.
- Generate analytical charts, reports, and dashboards.
- Document the methodology, results, and limitations.

## Dataset Information

| Attribute | Details |
|---|---|
| Dataset | Help Desk Tickets |
| Source | Mendeley Data |
| Version | 3 |
| Raw records | 66,691 |
| Raw columns | 58 |
| Cleaned columns | 66 |
| Contributor | Mohammad Abdellatif |
| DOI | https://doi.org/10.17632/btm76zndnt.3 |
| License | CC BY 4.0 |

## Key Analytical Results

The current project KPI output reports:

| KPI | Result |
|---|---:|
| Total Tickets | 66,691 |
| Resolved Tickets | 65,838 |
| Pending Tickets | 853 |
| Met SLA Tickets | 9,966 |
| Breached SLA Tickets | 55,872 |
| SLA Compliance (all tickets) | 14.94% |
| Breached Tickets (all tickets) | 83.78% |
| Non-compliant including pending | 85.06% |
| Average Resolution Time | 18,482.55 hours |
| Median Resolution Time | 837.81 hours |
| Reopen Rate | 3.18% |
| Unassigned Ticket Rate | 46.55% |

### KPI Definitions

- **Total Tickets:** Total number of records in the cleaned dataset.
- **Resolved Tickets:** Tickets with a valid calculated resolution time.
- **Pending Tickets:** Tickets without a valid calculated resolution time.
- **SLA Compliance:** Met SLA tickets divided by total tickets, multiplied by 100.
- **Average Resolution Time:** Mean of valid resolution times in hours.
- **Median Resolution Time:** Median of valid resolution times in hours.
- **Reopen Rate:** Reopened tickets divided by total tickets, multiplied by 100.
- **Unassigned Rate:** Tickets marked Unassigned divided by total tickets, multiplied by 100.

These figures are based on the current cleaned dataset and KPI output. They should be regenerated after any change to the cleaning or SLA calculation logic.

## SLA Assumptions

The current Python cleaning script applies the following project-defined targets:

| Priority | SLA Target |
|---|---:|
| Blocker | 4 hours |
| Critical | 4 hours |
| Highest | 4 hours |
| High | 24 hours |
| Medium | 48 hours |
| Low | 72 hours |
| Lowest | 96 hours |
| Other / Unknown | 48 hours (default) |

These are analytical assumptions used by this project. They are not verified official SLA commitments of the original organization.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SQLite
- SQL
- Jupyter Notebook
- Microsoft Excel
- Power BI
- Streamlit
- Pytest

## Repository Structure

```text
IT-Help-Desk-Ticket-Analysis/
│
├── app/
│   └── streamlit_app.py
│
├── data/
│   ├── raw/
│   │   ├── issues.csv
│   │   └── FEATURES.md
│   └── clean/
│       └── cleaned_issues.csv
│
├── docs/
│   ├── problem_statement.md
│   ├── synopsis.md
│   ├── SRS.md
│   ├── dataset_selection.md
│   ├── data_model.md
│   ├── data_dictionary.xlsx
│   ├── final_report.md
│   ├── powerbi_guide.md
│   └── viva_qa.md
│
├── notebook/
│   └── analysis.ipynb
│
├── powerbi/
│   └── helpdesk_dashboard.pbix
│
├── reports/
│   ├── charts/
│   ├── final_report.pdf
│   ├── helpdesk_excel_report.xlsx
│   └── kpis.json
│
├── sql/
│   ├── schema.sql
│   └── queries.sql
│
├── src/
│   ├── clean_data.py
│   ├── load_database.py
│   └── analysis.py
│
├── tests/
│   └── test_pipeline.py
│
└── requirements.txt
```

The SQLite database `data/clean/helpdesk.db` is generated when the database loading script is executed.

## How to Run the Project

Run these commands from the project root directory.

### 1. Create a virtual environment

```bash
python -m venv .venv
```

### 2. Activate the environment (Windows PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run data cleaning

```bash
python src/clean_data.py
```

This generates:

`data/clean/cleaned_issues.csv`

### 5. Load data into SQLite

```bash
python src/load_database.py
```

This creates:

`data/clean/helpdesk.db`

### 6. Generate KPIs and charts

```bash
python src/analysis.py
```

This generates KPI information and analytical charts inside the `reports/` directory.

### 7. Run the Streamlit dashboard

```bash
python -m streamlit run app/streamlit_app.py
```

### 8. Run automated tests

```bash
pytest -v
```

## Database Information

The current SQL implementation uses SQLite and a central table named `tickets`.

The table stores ticket identifiers, project details, issue type, priority, assignee, timestamps, resolution time, and SLA information.

SQL files:

- `sql/schema.sql`
- `sql/queries.sql`

The current database implementation is a single-table relational model. Separate dimension tables and a fully implemented Star Schema are not included in the current SQLite schema.

## Project Outputs

The repository contains:

- Cleaned help-desk ticket dataset.
- SQLite database generation script.
- SQL schema and analytical queries.
- Python KPI and chart generation script.
- Five analytical chart images.
- KPI JSON output.
- Excel analytical workbook.
- Power BI dashboard file.
- Streamlit dashboard application.
- Project documentation and automated tests.

## Limitations and Assumptions

- The dataset represents a particular help-desk environment.
- Some fields contain missing or masked information.
- SLA targets are project-defined assumptions.
- Unknown or unmapped priorities currently receive a default SLA target of 48 hours.
- Resolution time is calculated using calendar hours.
- Weekend and business-hour adjustments are not currently applied.
- Missing or invalid resolution timestamps are classified as Pending.
- Unassigned ticket percentage is descriptive and does not independently prove the cause of resolution delays.
- The current database scripts use SQLite, not Oracle SQL.
- The analysis is descriptive and does not establish causal relationships.

## Dataset Attribution

Mohammad Abdellatif, Help Desk Tickets Dataset, Mendeley Data, Version 3.

https://doi.org/10.17632/btm76zndnt.3

License: CC BY 4.0.