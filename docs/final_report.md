# Final Project Report
## IT Help-Desk Ticket Analysis

## 1. Executive Summary

This project analyzes IT help-desk ticket records to evaluate ticket volume, resolution time, Service Level Agreement (SLA) performance, ticket priorities, reopened tickets, and assignment patterns.

The project processes 66,691 ticket records containing 58 original attributes. Python is used for data cleaning and analysis, SQLite is used for database storage, and visualization tools are used to present analytical findings.

The objective is to transform raw ticket records into meaningful performance indicators that can help understand support operations and identify areas requiring further investigation.

## 2. Problem Statement

IT help-desk teams handle tickets across different projects, issue categories, and priority levels. Without structured analysis, it can be difficult to monitor resolution times, identify SLA breaches, understand pending workloads, and evaluate ticket assignment patterns.

This project addresses these challenges by:

- Cleaning and preparing help-desk ticket data.
- Calculating ticket resolution time.
- Defining priority-based SLA targets for analytical purposes.
- Identifying tickets that met or breached the defined SLA targets.
- Analyzing reopened, pending, and unassigned tickets.
- Generating reports, charts, and interactive dashboard views.

## 3. Dataset Description

| Attribute | Details |
|---|---|
| Dataset Name | Help Desk Tickets |
| Source | Mendeley Data |
| Version | 3 |
| Original Records | 66,691 |
| Original Attributes | 58 |
| Cleaned Attributes | 66 |
| Contributor | Mohammad Abdellatif |
| DOI | https://doi.org/10.17632/btm76zndnt.3 |
| License | CC BY 4.0 |

The dataset contains ticket identifiers, project information, issue types, priority levels, assignee information, timestamps, and workflow-related attributes.

## 4. Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SQLite
- SQL
- Streamlit
- Power BI
- Microsoft Excel
- Jupyter Notebook

## 5. Data Cleaning and Preparation

The Python cleaning script performs the following operations:

1. Reads the original CSV dataset.
2. Removes duplicate ticket records using the ticket ID.
3. Converts ticket identifiers into appropriate numeric data types.
4. Handles missing assignee information by assigning the label `Unassigned`.
5. Handles missing resolution information using the label `Unresolved`.
6. Converts timestamp columns into datetime values.
7. Standardizes priority, issue type, and status labels.
8. Handles missing workflow duration values.
9. Calculates resolution time in hours.
10. Identifies invalid negative resolution durations.
11. Assigns project-defined SLA targets based on ticket priority.
12. Classifies tickets into Met SLA, Breached SLA, and Pending.
13. Identifies reopened tickets using the available workflow attribute.
14. Generates date-related columns for further analysis.
15. Saves the processed dataset as a cleaned CSV file.

## 6. SLA Target Definitions

The project uses the following assumed SLA targets:

| Priority | Target |
|---|---:|
| Blocker | 4 hours |
| Critical | 4 hours |
| Highest | 4 hours |
| High | 24 hours |
| Medium | 48 hours |
| Low | 72 hours |
| Lowest | 96 hours |
| Other / Unknown | 48 hours (default) |

These thresholds are project-defined analytical assumptions. They have not been verified as the official SLA policy of the original organization.

Resolution time is calculated using elapsed calendar hours between ticket creation and resolution timestamps.

## 7. Key Performance Indicators

### 7.1 Total Tickets

The total number of ticket records analyzed.

**Formula:**

Total Tickets = Count of all ticket records

**Result:** 66,691

### 7.2 Resolved Tickets

Tickets with a valid calculated resolution time.

**Result:** 65,838

### 7.3 Pending Tickets

Tickets without a valid calculated resolution time.

**Result:** 853

### 7.4 SLA Compliance Percentage

The percentage of all tickets classified as Met SLA.

**Formula:**

SLA Compliance = (Met SLA Tickets / Total Tickets) × 100

**Result:** 14.94%

### 7.5 Average Resolution Time

The average elapsed time taken to resolve tickets.

**Formula:**

Average Resolution Time = Sum of valid resolution hours / Number of resolved tickets

**Result:** 18,482.55 hours

### 7.6 Median Resolution Time

The middle value of the valid resolution time observations.

**Result:** 837.81 hours

The median is included because extreme resolution durations can influence the average.

### 7.7 Reopen Rate

The percentage of tickets flagged as reopened.

**Result:** 3.18%

### 7.8 Unassigned Ticket Rate

The percentage of tickets marked as Unassigned.

**Result:** 46.55%

## 8. Analytical Results

The current KPI output gives the following results:

| Metric | Value |
|---|---:|
| Total Tickets | 66,691 |
| Resolved Tickets | 65,838 |
| Pending Tickets | 853 |
| Met SLA Tickets | 9,966 |
| Breached SLA Tickets | 55,872 |
| SLA Compliance | 14.94% |
| Average Resolution Time | 18,482.55 hours |
| Median Resolution Time | 837.81 hours |
| Reopen Rate | 3.18% |
| Unassigned Rate | 46.55% |

### 8.1 SLA Performance

Out of 66,691 tickets:

- 9,966 tickets were classified as Met SLA.
- 55,872 tickets were classified as Breached SLA.
- 853 tickets were classified as Pending.

The percentage of breached tickets across all records is approximately 83.78%.

When pending tickets are also included in the non-compliant category, the percentage becomes approximately 85.06%.

Pending tickets are kept separate from breached tickets because they do not have a valid resolution time.

### 8.2 Resolution Time

The average resolution time is 18,482.55 hours, while the median resolution time is 837.81 hours.

The difference between these values indicates a highly uneven distribution of resolution durations, where some tickets have considerably longer resolution times.

Further investigation of unusually long-duration tickets may help identify records and workflow stages requiring attention.

### 8.3 Reopened Tickets

The reported reopen rate is 3.18%.

This indicates that 3.18% of the ticket records are flagged as reopened according to the available workflow data.

This metric alone does not establish whether the original technical fixes were successful or unsuccessful.

### 8.4 Unassigned Tickets

The unassigned ticket rate is 46.55%.

This indicates that a considerable share of ticket records has no assigned engineer in the cleaned dataset.

This observation highlights an area worth investigating. However, the percentage alone does not establish that unassigned status caused longer resolution times or SLA breaches.

## 9. Dashboard and Visualization

The project includes a Streamlit dashboard for interactive exploration of ticket records.

The dashboard provides:

1. Priority filter.
2. SLA status filter.
3. Total ticket count.
4. SLA compliance percentage.
5. Median resolution time.
6. Reopen rate.
7. SLA status distribution chart.
8. Ticket distribution by priority.
9. Top projects by ticket volume.
10. Filtered ticket details.
11. CSV download option.

Power BI and Excel outputs are also included in the project repository for additional reporting and visualization.

## 10. Business Recommendations

Based on the descriptive findings, the following improvements can be considered:

### 10.1 Improve Ticket Assignment

Investigate the high unassigned ticket percentage and review the ticket assignment process.

Automated routing rules may be evaluated to improve assignment consistency.

### 10.2 Review SLA Policies

Review the priority-based SLA targets with the relevant operations team.

The current targets are analytical assumptions and should be validated before using them for actual operational decisions.

### 10.3 Monitor Long Resolution Durations

Investigate tickets with unusually long resolution times and identify the workflow stages associated with extended durations.

### 10.4 Improve Priority Classification

Review tickets with Unknown or missing priority information and consider stronger validation rules during ticket creation.

### 10.5 Monitor Reopened Tickets

Analyze reopened ticket records to understand recurring issues and identify opportunities for improving resolution processes.

## 11. Project Limitations

- The analysis depends on the completeness and accuracy of the supplied dataset.
- SLA thresholds are project-defined assumptions rather than verified organizational policies.
- Resolution time currently uses elapsed calendar hours.
- Weekend and business-hour adjustments are not implemented.
- Pending tickets are separated from breached tickets.
- Missing timestamps can affect resolution time calculations.
- The unassigned rate does not prove a causal relationship with SLA breaches.
- The current SQLite implementation uses a single central tickets table.
- The current SQL implementation is SQLite-based.
- The analysis is descriptive and does not establish causal relationships.

## 12. Conclusion

The IT Help-Desk Ticket Analysis project transforms raw help-desk records into a structured dataset suitable for analysis and reporting.

Using Python, SQLite, SQL, and visualization tools, the project evaluates ticket volume, resolution time, SLA performance, reopening patterns, and assignment information.

The results highlight areas such as SLA performance, long resolution durations, and unassigned ticket records that may benefit from further operational investigation.

The project demonstrates an end-to-end data analytics workflow, from data preparation and database storage to KPI calculation, visualization, and reporting.

## 13. Dataset Attribution

Mohammad Abdellatif, Help Desk Tickets Dataset, Mendeley Data, Version 3.

https://doi.org/10.17632/btm76zndnt.3

License: CC BY 4.0.