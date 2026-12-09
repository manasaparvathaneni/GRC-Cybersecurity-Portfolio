python -c "import sqlite3"; 

import csv

findings = [
    {
        "id": "GRC-007",
        "description": "Terminated employee retaining active EHR access",
        "inherent_likelihood": 4,
        "inherent_impact": 5,
        "residual_likelihood": 2,
        "residual_impact": 5
    },
    {
        "id": "GRC-008",
        "description": "EHR billing user has MFA disabled",
        "inherent_likelihood": 3,
        "inherent_impact": 5,
        "residual_likelihood": 1,
        "residual_impact": 5
    },
    {
        "id": "GRC-009",
        "description": "Backup storage encryption disabled",
        "inherent_likelihood": 4,
        "inherent_impact": 4,
        "residual_likelihood": 3,
        "residual_impact": 4
    }
]

def classify_risk(score):
    if score <= 4:
        return "Low"
    elif score <= 9:
        return "Moderate"
    elif score <= 16:
        return "High"
    else:
        return "Critical"

report = []

for finding in findings:

    inherent_score = (
        finding["inherent_likelihood"]
        * finding["inherent_impact"]
    )

    residual_score = (
        finding["residual_likelihood"]
        * finding["residual_impact"]
    )

    inherent_rating = classify_risk(inherent_score)
    residual_rating = classify_risk(residual_score)

    report.append({
        "Finding ID": finding["id"],
        "Risk Description": finding["description"],
        "Inherent Likelihood": finding["inherent_likelihood"],
        "Inherent Impact": finding["inherent_impact"],
        "Inherent Risk Score": inherent_score,
        "Inherent Risk Rating": inherent_rating,
        "Residual Likelihood": finding["residual_likelihood"],
        "Residual Impact": finding["residual_impact"],
        "Residual Risk Score": residual_score,
        "Residual Risk Rating": residual_rating
    })

with open("MediCare_Automated_Risk_Assessment.csv",
          "w", newline="") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=report[0].keys()
    )

    writer.writeheader()
    writer.writerows(report)

print("Automated Risk Assessment Report generated successfully.")

for item in report:
    print(
        item["Finding ID"],
        "| Inherent:", item["Inherent Risk Score"],
        item["Inherent Risk Rating"],
        "| Residual:", item["Residual Risk Score"],
        item["Residual Risk Rating"]
    )

