# Project 6 – GRC Engineering: Automated Security Control Monitoring & Risk Assessment

**Organization:** MediCare Solutions Inc. (Fictional)  
**Project Type:** Independent Practical GRC Engineering Lab  
**Framework Reference:** NIST Cybersecurity Framework (CSF) 2.0  
**Tools:** Python, SQLite, SQL, Excel, CSV  
**Date:** December 2026

## Project Overview

This project demonstrates how lightweight automation and structured data can support practical GRC activities, including security control monitoring, risk assessment, evidence validation, remediation tracking, and management reporting.

Using fictional healthcare technology data, I developed a workflow combining Python scripts, a local SQLite database, SQL queries, CSV reports, and an Excel dashboard.

## Assessment Areas

- Identity and access management
- Vulnerability and patch management
- Data protection and encryption
- Backup monitoring and recovery readiness
- Risk assessment and remediation tracking
- Evidence validation and management reporting

## Technical Implementation

**Python Automation**
- Identified terminated-user access concerns and MFA exceptions.
- Calculated inherent and residual risk scores.
- Tracked finding status, overdue actions, and escalation indicators.
- Evaluated evidence completeness before recommending closure.

**SQLite and SQL**
- Created a local database with employee access, termination, and GRC findings tables.
- Used SELECT, WHERE, JOIN, CASE, UPDATE, COUNT, and GROUP BY.
- Queried and summarized security exceptions and remediation status.

**Reporting**
- Generated CSV reports for access assessments, risk tracking, evidence validation, and SQL findings.
- Developed an Excel executive dashboard and management action tracker.

## Illustrative Risk Assessment Results

| Finding | Security Issue | Inherent Risk | Residual Risk |
|---|---|---:|---:|
| GRC-007 | Terminated employee retaining EHR access | Critical (20) | High (10) |
| GRC-008 | EHR billing user without MFA | High (15) | Moderate (5) |
| GRC-009 | Backup storage encryption disabled | High (16) | High (12) |

Risk scores use a 1–5 likelihood and impact scale. Ratings and thresholds are project-specific assumptions.

## Evidence Validation

The exercise uses a finding lifecycle to prevent premature closure:

- **Open:** Issue remains unresolved.
- **Pending Validation:** Supporting evidence is incomplete or requires review.
- **Eligible for Closure:** Evidence appears complete and requires authorized closure approval.
- **Closed:** Evidence has been reviewed and closure documented.

## Skills Demonstrated

- GRC control monitoring and assessment
- Risk scoring and prioritization
- Access control and MFA exception review
- Evidence validation and remediation oversight
- Python scripting and automation fundamentals
- SQL querying and SQLite database management
- CSV reporting and Excel dashboard development

## Portfolio Deliverables

- Python automation scripts
- SQLite database and SQL exercises
- CSV assessment and reporting outputs
- Excel GRC executive dashboard
- Professional portfolio case study

## Portfolio Disclaimer

This is an independent, self-directed portfolio exercise using fictional data. It does not represent paid client work, production deployment, or an independent compliance audit. No live systems or real employee or patient records were accessed. The scripts do not connect to production platforms or security tools. Automated results require analyst review and validation. This work does not provide a HIPAA compliance determination, certification, or legal opinion.
