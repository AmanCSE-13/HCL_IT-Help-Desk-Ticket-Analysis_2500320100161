
# Software Requirements Specification (SRS)

## 1. Purpose

This document describes the requirements for the IT Help Desk Ticket Analysis project.

The project analyzes historical help-desk ticket records using Python and SQL and presents findings through Excel reports, Power BI dashboards, and a Streamlit application.

## 2. Scope

The project provides an analytical workflow for:

- Loading help-desk ticket data.
- Cleaning and preprocessing records.
- Calculating ticket resolution time.
- Analyzing ticket priorities, issue types, and projects.
- Evaluating SLA performance using documented assumptions.
- Identifying reopened, pending, and unassigned tickets.
- Generating reports, charts, and dashboards.

This project focuses on historical ticket analysis. It is not a live ticket-management system.

## 3. Intended Users

- Project stakeholders and reviewers.
- IT support analysts.
- Help-desk management teams.
- Users interested in ticket performance analysis.

## 4. Functional Requirements

- FR-01: Load help-desk ticket records from the selected dataset.
- FR-02: Identify and handle duplicate ticket records.
- FR-03: Process timestamp fields.
- FR-04: Calculate ticket resolution time using available timestamps.
- FR-05: Analyze tickets by priority, issue type, and project.
- FR-06: Calculate SLA compliance and breach metrics using documented project assumptions.
- FR-07: Identify reopened and unresolved tickets.
- FR-08: Support SQL-based ticket analysis.
- FR-09: Generate analytical summaries and charts.
- FR-10: Provide dashboard-based visualization.
- FR-11: Support ticket filtering and CSV export.

## 5. Non-Functional Requirements

### NFR-01 Reproducibility
The analytical workflow should be executable using documented instructions.

### NFR-02 Reliability
The system should handle missing and invalid values appropriately.

### NFR-03 Maintainability
Source code, datasets, SQL scripts, and reports should be organized into separate folders.

### NFR-04 Usability
The dashboard should provide understandable charts, labels, filters, and performance indicators.

### NFR-05 Data Protection
The project should not publish confidential information or unauthorized credentials.

## 6. Technologies Used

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

## 7. Data Requirements

The project uses the Help Desk Tickets dataset from Mendeley Data, Version 3.

Dataset DOI: https://doi.org/10.17632/btm76zndnt.3

The dataset contains ticket identifiers, priorities, issue types, status information, timestamps, and workflow-related fields.

## 8. Constraints and Assumptions

- The analysis is based on the selected historical dataset.
- The dataset contains missing or masked information.
- SLA targets are based on documented project assumptions, not verified official organizational commitments.
- Resolution time is calculated using calendar hours.
- Weekend and business-hour adjustments are not currently applied.
- Unknown or unmapped priorities receive a default SLA target of 48 hours.
- SQLite is used for the current database implementation.
- The analysis is descriptive and does not establish causal relationships.

## 9. Acceptance Criteria

- Dataset source and attribution are documented.
- Data cleaning scripts execute successfully.
- Resolution time is calculated using available timestamps.
- SLA metrics are calculated using documented definitions.
- Ticket analysis by priority and project is available.
- SQL queries execute against the prepared database.
- Analytical reports and dashboard visualizations are available.
- Project limitations and assumptions are documented.
- Automated pipeline tests execute successfully.

## 10. Future Improvements

- Add business-day resolution time analysis.
- Expand dashboard filters and drill-down functionality.
- Improve automated data-quality validation.
- Add additional analytical reports.
- Implement a dimensional data model if required in future.
