
import csv

findings = [
    {
        "id": "GRC-003",
        "patch_report": "Provided",
        "installation_logs": "Provided",
        "vulnerability_scan": "Provided",
        "vulnerability_status": "Not Detected",
        "evidence_review": "Verified"
    },
    {
        "id": "GRC-005",
        "patch_report": "Provided",
        "installation_logs": "Missing",
        "vulnerability_scan": "Provided",
        "vulnerability_status": "Not Detected",
        "evidence_review": "Incomplete"
    },
    {
        "id": "GRC-006",
        "patch_report": "Provided",
        "installation_logs": "Provided",
        "vulnerability_scan": "Provided",
        "vulnerability_status": "Detected",
        "evidence_review": "Verified"
    }
]

report = []

for finding in findings:

    if finding["vulnerability_status"] == "Detected":
        status = "Open"
        action = "Further remediation required"

    elif (
        finding["patch_report"] == "Provided"
        and finding["installation_logs"] == "Provided"
        and finding["vulnerability_scan"] == "Provided"
        and finding["evidence_review"] == "Verified"
        and finding["vulnerability_status"] == "Not Detected"
    ):
        status = "Eligible for Closure"
        action = "Obtain authorized closure approval"

    else:
        status = "Pending Validation"
        action = "Obtain missing or incomplete evidence"

    report.append({
        "Finding ID": finding["id"],
        "Patch Report": finding["patch_report"],
        "Installation Logs": finding["installation_logs"],
        "Vulnerability Scan": finding["vulnerability_scan"],
        "Vulnerability Status": finding["vulnerability_status"],
        "Evidence Review": finding["evidence_review"],
        "Finding Status": status,
        "Recommended Action": action
    })

with open("MediCare_Evidence_Validation_Report.csv",
          "w", newline="") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=report[0].keys()
    )

    writer.writeheader()
    writer.writerows(report)

print("Evidence Validation Report generated successfully.")

for item in report:
    print(item["Finding ID"], "|", item["Finding Status"])
