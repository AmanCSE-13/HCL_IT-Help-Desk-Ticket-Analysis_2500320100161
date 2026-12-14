
# P4 – Dataset Selection

## 1. Selected Dataset

Help Desk Tickets

## 2. Dataset Source

- Platform: Mendeley Data
- Dataset Version: 3
- Contributor: Mohammad Abdellatif
- DOI: 10.17632/btm76zndnt.3
- Dataset URL: https://data.mendeley.com/datasets/btm76zndnt/3
- License: CC BY 4.0

## 3. Dataset Description

The selected dataset contains IT help-desk ticket records and related workflow information.

The source describes records covering the period from January 2007 to March 2023.

Some information has been masked to protect the data provider's privacy.

## 4. Dataset Files

The project uses the following files:

- data/raw/issues.csv – Original ticket records.
- data/raw/FEATURES.md – Dataset field descriptions.
- data/clean/cleaned_issues.csv – Processed ticket records.

## 5. Dataset Statistics

The available project dataset contains:

- Raw records: 66,691
- Raw columns: 58
- Cleaned records: 66,691
- Cleaned columns: 66

These statistics should be revalidated whenever the cleaning pipeline is modified.

## 6. Why This Dataset Was Selected

The dataset contains information about:

- Ticket type.
- Ticket priority.
- Ticket status.
- Ticket creation date.
- Ticket resolution date.
- Support assignee.
- Workflow information.

These fields support descriptive analysis of ticket volume, resolution time, priority distribution, and SLA performance.

## 7. Data Preparation

The dataset is processed using Python and Pandas.

The cleaning process includes:

- Removing duplicate ticket identifiers.
- Converting timestamp columns into datetime format.
- Handling missing assignee values.
- Handling missing resolution descriptions.
- Standardizing selected categorical fields.
- Creating additional analytical columns.
- Calculating resolution time.
- Classifying tickets using project-defined SLA targets.

## 8. Dataset Limitations

- The dataset represents one particular help-desk environment.
- Some fields are masked.
- Dataset patterns should not be generalized to all organizations.
- SLA targets used in the project are analytical assumptions and may not represent the original organization's official SLA policy.
- Resolution time depends on the availability and validity of timestamp fields.

## 9. Attribution

The original dataset contributor and source must be acknowledged.

Mohammad Abdellatif, Help Desk Tickets Dataset, Mendeley Data, Version 3.

DOI: https://doi.org/10.17632/btm76zndnt.3

License: CC BY 4.0
