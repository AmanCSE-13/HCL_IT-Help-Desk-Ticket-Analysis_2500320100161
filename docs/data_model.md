
# P7 – IT Help Desk Database Model

## 1. Overview

The project uses SQLite to store and query cleaned help-desk ticket records.

The current database implementation uses a central tickets table containing ticket details, priority, assignee, timestamps, resolution time, and SLA information.

## 2. Database Table

### tickets

The tickets table stores help-desk ticket records.

The table includes the following important fields:

| Column | Description |
|---|---|
| id | Unique ticket identifier |
| issue_num | Ticket number |
| issue_proj | Project identifier |
| issue_reporter | Ticket reporter |
| issue_assignee | Assigned support person |
| is_assigned | Assignment indicator |
| issue_type | Type of issue |
| issue_priority | Ticket priority |
| issue_created | Ticket creation timestamp |
| issue_resolution_date | Ticket resolution timestamp |
| issue_resolution | Resolution information |
| issue_status | Ticket status |
| resolution_time_hours | Calculated resolution time |
| sla_target_hours | Project-defined SLA target |
| sla_status | SLA classification |
| is_reopened | Reopened ticket indicator |
| created_year | Ticket creation year |
| created_month | Ticket creation month |

## 3. Database Relationships

The current SQLite implementation uses one central tickets table.

It does not currently implement separate project, agent, priority, or date dimension tables.

## 4. Database Indexes

The SQLite schema creates indexes on:

- issue_proj
- issue_priority
- sla_status

These indexes support commonly used filtering and analytical queries.

## 5. Data Flow

Raw CSV Dataset
       |
       v
Python Data Cleaning
       |
       v
Cleaned CSV Dataset
       |
       v
SQLite Database
       |
       v
SQL Analytical Queries
       |
       v
Reports and Dashboards

## 6. Database Purpose

The database supports:

- Ticket volume analysis.
- Priority-wise ticket analysis.
- SLA compliance analysis.
- Project-wise ticket analysis.
- Agent workload analysis.
- Resolution time analysis.

## 7. Future Improvements

A dimensional Star Schema can be implemented in a future version to support more advanced Power BI reporting.
