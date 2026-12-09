
employees = [
    {
        "id": "E201",
        "employment": "Terminated",
        "account": "Disabled",
        "mfa": "Disabled",
        "system": "EHR",
        "evidence": "Not Verified"
    },
    {
        "id": "E202",
        "employment": "Active",
        "account": "Active",
        "mfa": "Disabled",
        "system": "EHR",
        "evidence": "Not Verified"
    },
    {
        "id": "E203",
        "employment": "Active",
        "account": "Active",
        "mfa": "Enabled",
        "system": "HR Portal",
        "evidence": "Not Verified"
    },
    {
        "id": "E204",
        "employment": "Terminated",
        "account": "Disabled",
        "mfa": "Disabled",
        "system": "Patient App",
        "evidence": "Verified"
    }
]

print("=" * 65)
print("MEDICARE SOLUTIONS INC.")
print("AUTOMATED IAM CONTROL ASSESSMENT REPORT")
print("Assessment Date: December 2, 2026")
print("=" * 65)

for employee in employees:

    if (
        employee["employment"] == "Terminated"
        and employee["account"] == "Active"
    ):
        finding = "Terminated employee retains active access"
        status = "Open - Immediate Remediation"
        risk = "High"
        action = "Disable account and investigate access logs"

    elif (
        employee["employment"] == "Terminated"
        and employee["account"] == "Disabled"
    ):
        if employee["evidence"] == "Verified":
            finding = "Access removal successfully validated"
            status = "Closed"
            risk = "No open access exception identified"
            action = "Retain evidence and closure record"

        elif employee["evidence"] == "Incomplete":
            finding = "Access removal evidence is incomplete"
            status = "Pending Validation"
            risk = "Requires Review"
            action = "Obtain additional remediation evidence"

        else:
            finding = "Access removal requires evidence validation"
            status = "Pending Validation"
            risk = "Requires Review"
            action = "Review deactivation records and access logs"

    elif (
        employee["employment"] == "Active"
        and employee["account"] == "Active"
        and employee["mfa"] == "Disabled"
    ):
        finding = "MFA configuration exception"
        status = "Open - Requires Review"
        risk = "High - Subject to Validation"
        action = "Validate MFA requirements and enforce MFA where required"

    else:
        finding = "No exception identified"
        status = "No Finding"
        risk = "No exception identified"
        action = "Continue periodic access reviews"

    print("\nEmployee ID:", employee["id"])
    print("Employment Status:", employee["employment"])
    print("System:", employee["system"])
    print("Account Status:", employee["account"])
    print("MFA Status:", employee["mfa"])
    print("Evidence Status:", employee["evidence"])
    print("Finding:", finding)
    print("Finding Status:", status)
    print("Risk Classification:", risk)
    print("Recommended Action:", action)
    print("-" * 65)

print("\nIAM CONTROL ASSESSMENT COMPLETED")
