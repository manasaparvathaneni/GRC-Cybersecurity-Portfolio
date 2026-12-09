

import csv
from datetime import datetime, date

assessment_date = date.today()

findings = [
    {
        "id": "GRC-001",
        "description": "Terminated employee E201 access requires validation",
        "risk": "High",
        "owner": "IT Operations Manager",
        "remediation": "Completed",
        "evidence": "Not Verified",
        "evidence_reference": "IAM-E201",
        "target_date": "2026-12-05"
    },
    {
        "id": "GRC-002",
        "description": "Active EHR billing account E202 has MFA disabled",
        "risk": "High",
        "owner": "Information Security Manager",
        "remediation": "Open",
        "evidence": "Not Verified",
        "evidence_reference": "IAM-E202",
        "target_date": "2026-12-05"
    },
    {
        "id": "GRC-003",
        "description": "Critical vulnerability on EHR server",
        "risk": "High",
        "owner": "IT Security Manager",
        "remediation": "Open",
        "evidence": "Incomplete",
        "evidence_reference": "VULN-V001",
        "target_date": "2026-12-02"
    },
    {
        "id": "GRC-004",
        "description": "Backup storage encryption at rest is disabled",
        "risk": "High",
        "owner": "IT Operations Manager",
        "remediation": "Open",
        "evidence": "Not Verified",
        "evidence_reference": "ENC-BACKUP",
        "target_date": "2026-12-09"
    }
]

report = []

for finding in findings:

    # Determine finding status
    if finding["remediation"] == "Open":
        status = "Open"
    elif finding["remediation"] == "Completed" and finding["evidence"] == "Verified":
        status = "Closed"
    else:
        status = "Pending Validation"

    # Calculate deadline status
    target_date = datetime.strptime(
        finding["target_date"], "%Y-%m-%d"
    ).date()

    if status == "Closed":
        deadline_status = "Not Applicable"
    elif target_date < assessment_date:
        deadline_status = "Overdue"
    else:
        deadline_status = "Within Target Date"

    # Determine management escalation
    if status != "Closed" and deadline_status == "Overdue":
        if finding["risk"] in ["High", "Critical"]:
            escalation = "Immediate Management Escalation Required"
        else:
            escalation = "Management Attention Required"
    else:
        escalation = "Routine Monitoring"

    # Recommend next action
    if status == "Closed":
        action = "Retain remediation and closure evidence"
    elif status == "Pending Validation" and deadline_status == "Overdue":
        action = "Obtain outstanding evidence and escalate validation delay"
    elif status == "Pending Validation":
        action = "Obtain and validate remediation evidence"
    elif deadline_status == "Overdue":
        action = "Obtain root cause, revised remediation date and compensating controls"
    else:
        action = "Complete remediation by the approved target date"

    report.append({
        "Finding ID": finding["id"],
        "Risk Description": finding["description"],
        "Risk Rating": finding["risk"],
        "Control Owner": finding["owner"],
        "Remediation Status": finding["remediation"],
        "Evidence Status": finding["evidence"],
        "Evidence Reference": finding["evidence_reference"],
        "Target Date": finding["target_date"],
        "Finding Status": status,
        "Deadline Status": deadline_status,
        "Management Escalation": escalation,
        "Recommended Action": action
    })

# Export results to CSV
with open("MediCare_GRC_Risk_Tracker.csv", "w", newline="") as file:
    fieldnames = report[0].keys()
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(report)

print("GRC Risk Tracker generated successfully.")
print("Assessment Date:", assessment_date)

for item in report:
    print(
        item["Finding ID"],
        "|", item["Finding Status"],
        "|", item["Deadline Status"],
        "|", item["Management Escalation"]
    )
