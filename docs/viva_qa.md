
# HCL Project Viva & Defense Q&A

### Q1: What was the size and structure of your raw dataset?

**Answer:** The dataset contained 66,691 IT help-desk tickets and 58 columns, including ticket metadata such as issue_proj, issue_priority, issue_type, timestamps, and workflow-related fields.

### Q2: What data cleaning steps did you perform in Python?

**Answer:** Removed duplicate ticket IDs, standardized timestamps, handled missing assignee and resolution values, processed workflow duration columns, and created analytical columns such as resolution_time_hours, sla_target_hours, sla_status, and is_reopened.

### Q3: How did you define SLA targets?

**Answer:** The project uses priority-based analytical assumptions:

- Blocker, Critical, Highest: 4 hours
- High: 24 hours
- Medium: 48 hours
- Low: 72 hours
- Lowest: 96 hours
- Unknown or unmapped priority: 48 hours by default

These are project assumptions, not verified official organizational SLA commitments.

### Q4: Why use both Median and Mean for resolution time?

**Answer:** The average resolution time is 18,482.55 hours, while the median is 837.81 hours. The difference indicates a highly skewed distribution where some long-duration tickets increase the average. The median better represents the typical ticket.

### Q5: How did you validate pipeline integrity?

**Answer:** I created an automated pytest suite in tests/test_pipeline.py. It checks:

- Cleaned CSV existence and expected row count.
- Unique ticket IDs.
- Valid SLA status values.
- SQLite database existence and row count.
- KPI JSON existence and total ticket count.
- Existence of all five generated charts.

The tests validate basic pipeline integrity and output availability. They do not independently verify every KPI calculation or chart value.
