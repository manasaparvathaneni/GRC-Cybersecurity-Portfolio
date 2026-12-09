
import sqlite3
import csv

# --------------------------------------------------
# 1. CONNECT TO DATABASE
# --------------------------------------------------

connection = sqlite3.connect("MediCare_GRC.db")
cursor = connection.cursor()

print("MediCare GRC database connected successfully!")


# --------------------------------------------------
# 2. CREATE EMPLOYEE ACCESS TABLE
# --------------------------------------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS Employee_Access (
    Employee_ID TEXT PRIMARY KEY,
    Employment_Status TEXT,
    System TEXT,
    Assigned_Role TEXT,
    MFA_Status TEXT
)
""")

# --------------------------------------------------
# 3. INSERT EMPLOYEE ACCESS RECORDS
# --------------------------------------------------

employees = [
    ("E201", "Terminated", "EHR", "Administrator", "Disabled"),
    ("E202", "Active", "EHR", "Billing User", "Disabled"),
    ("E203", "Active", "HR Portal", "Standard User", "Enabled"),
    ("E204", "Terminated", "Patient App", "Standard User", "Disabled")
]

cursor.executemany("""
INSERT OR REPLACE INTO Employee_Access
(Employee_ID, Employment_Status, System, Assigned_Role, MFA_Status)
VALUES (?, ?, ?, ?, ?)
""", employees)


# --------------------------------------------------
# 4. CREATE TERMINATION RECORDS TABLE
# --------------------------------------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS Termination_Records (
    Employee_ID TEXT PRIMARY KEY,
    Termination_Date TEXT,
    Access_Disabled TEXT
)
""")

termination_records = [
    ("E201", "2026-11-20", "Not Verified"),
    ("E204", "2026-11-25", "Not Disabled")
]

cursor.executemany("""
INSERT OR REPLACE INTO Termination_Records
(Employee_ID, Termination_Date, Access_Disabled)
VALUES (?, ?, ?)
""", termination_records)


# --------------------------------------------------
# 5. CREATE GRC FINDINGS TABLE
# --------------------------------------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS GRC_Findings (
    Finding_ID TEXT PRIMARY KEY,
    Employee_ID TEXT,
    System TEXT,
    Risk_Classification TEXT,
    Finding_Status TEXT,
    Evidence_Required TEXT,
    Recommended_Action TEXT,
    Management_Escalation TEXT
)
""")

# --------------------------------------------------
# 6. INSERT GRC FINDINGS
# --------------------------------------------------

findings = [
    (
        "GRC-010",
        "E204",
        "Patient App",
        "High",
        "Open",
        "Account deactivation logs and session revocation evidence",
        "Disable all access and investigate potential post-termination access",
        "Required"
    ),
    (
        "GRC-011",
        "E201",
        "EHR",
        "High",
        "Pending Validation",
        "Account status, deactivation records and access logs",
        "Verify account deactivation and investigate potential unauthorized access",
        "Review Required"
    )
]

cursor.executemany("""
INSERT OR REPLACE INTO GRC_Findings
(Finding_ID, Employee_ID, System, Risk_Classification,
Finding_Status, Evidence_Required, Recommended_Action,
Management_Escalation)
VALUES (?, ?, ?, ?, ?, ?, ?, ?)
""", findings)

connection.commit()

print("Employee, termination and GRC records inserted successfully!")


# --------------------------------------------------
# 7. SELECT EMPLOYEES WITH MFA DISABLED
# --------------------------------------------------

cursor.execute("""
SELECT Employee_ID, System, Assigned_Role, MFA_Status
FROM Employee_Access
WHERE MFA_Status = 'Disabled'
""")

print("\nEMPLOYEES WITH MFA DISABLED")

for record in cursor.fetchall():
    print(record)


# --------------------------------------------------
# 8. JOIN EMPLOYEE AND TERMINATION RECORDS
# --------------------------------------------------

cursor.execute("""
SELECT
    Employee_Access.Employee_ID,
    Employee_Access.System,
    Employee_Access.Assigned_Role,
    Termination_Records.Termination_Date,
    Termination_Records.Access_Disabled
FROM Employee_Access
INNER JOIN Termination_Records
ON Employee_Access.Employee_ID = Termination_Records.Employee_ID
""")

print("\nEMPLOYEE TERMINATION REVIEW")

for record in cursor.fetchall():
    print(record)


# --------------------------------------------------
# 9. IDENTIFY ACCESS REMOVAL EXCEPTIONS
# --------------------------------------------------

cursor.execute("""
SELECT
    Employee_Access.Employee_ID,
    Employee_Access.System,
    Termination_Records.Access_Disabled
FROM Employee_Access
INNER JOIN Termination_Records
ON Employee_Access.Employee_ID = Termination_Records.Employee_ID
WHERE Termination_Records.Access_Disabled
IN ('Not Disabled', 'Not Verified')
""")

print("\nACCESS REMOVAL EXCEPTIONS")

for record in cursor.fetchall():
    print(record)


# --------------------------------------------------
# 10. CLASSIFY FINDINGS USING CASE
# --------------------------------------------------

cursor.execute("""
SELECT
    CASE
        WHEN Termination_Records.Access_Disabled = 'Not Disabled'
        THEN 'GRC-010'
        ELSE 'GRC-011'
    END AS Finding_ID,
    Employee_Access.Employee_ID,
    Employee_Access.System,
    CASE
        WHEN Termination_Records.Access_Disabled = 'Not Disabled'
        THEN 'Terminated employee access not disabled'
        ELSE 'Termination access status not verified'
    END AS Finding_Description,
    CASE
        WHEN Termination_Records.Access_Disabled = 'Not Disabled'
        THEN 'Remediate access immediately'
        ELSE 'Validate account deactivation status'
    END AS Recommended_Action
FROM Employee_Access
INNER JOIN Termination_Records
ON Employee_Access.Employee_ID = Termination_Records.Employee_ID
WHERE Termination_Records.Access_Disabled
IN ('Not Disabled', 'Not Verified')
""")

case_results = cursor.fetchall()

print("\nSQL GRC EXCEPTION CLASSIFICATION")

for record in case_results:
    print(record)


# --------------------------------------------------
# 11. DISPLAY HIGH-RISK FINDINGS
# --------------------------------------------------

cursor.execute("""
SELECT Finding_ID, Employee_ID, System,
       Risk_Classification, Finding_Status
FROM GRC_Findings
WHERE Risk_Classification = 'High'
""")

print("\nHIGH-RISK GRC FINDINGS")

for record in cursor.fetchall():
    print(record)


# --------------------------------------------------
# 12. DISPLAY UNRESOLVED FINDINGS
# --------------------------------------------------

cursor.execute("""
SELECT Finding_ID, Employee_ID, Finding_Status
FROM GRC_Findings
WHERE Finding_Status IN ('Open', 'Pending Validation')
""")

print("\nUNRESOLVED GRC FINDINGS")

for record in cursor.fetchall():
    print(record)


# --------------------------------------------------
# 13. DISPLAY MANAGEMENT ESCALATIONS
# --------------------------------------------------

cursor.execute("""
SELECT Finding_ID, Employee_ID, System,
       Risk_Classification, Finding_Status,
       Management_Escalation
FROM GRC_Findings
WHERE Management_Escalation IN ('Required', 'Review Required')
""")

print("\nMANAGEMENT ESCALATION REPORT")

for record in cursor.fetchall():
    print(record)


# --------------------------------------------------
# 14. SIMULATE AUTHORIZED CLOSURE OF GRC-010
# --------------------------------------------------

# Training simulation:
# Evidence was reviewed and authorized closure approval
# was obtained for this example.

cursor.execute("""
UPDATE GRC_Findings
SET Finding_Status = 'Closed',
    Management_Escalation = 'Not Required'
WHERE Finding_ID = 'GRC-010'
""")

connection.commit()

print("\nGRC-010 simulated closure completed.")


# --------------------------------------------------
# 15. VERIFY FINDING STATUS
# --------------------------------------------------

cursor.execute("""
SELECT Finding_ID, Finding_Status, Management_Escalation
FROM GRC_Findings
WHERE Finding_ID = 'GRC-010'
""")

print("\nGRC-010 CLOSURE VERIFICATION")
print(cursor.fetchone())


# --------------------------------------------------
# 16. GENERATE FINDINGS STATUS SUMMARY
# --------------------------------------------------

cursor.execute("""
SELECT Finding_Status, COUNT(*)
FROM GRC_Findings
GROUP BY Finding_Status
ORDER BY Finding_Status
""")

summary = cursor.fetchall()

print("\nGRC FINDINGS STATUS SUMMARY")

for status, count in summary:
    print(status, ":", count)


# --------------------------------------------------
# 17. COUNT FINDINGS REQUIRING ATTENTION
# --------------------------------------------------

cursor.execute("""
SELECT COUNT(*)
FROM GRC_Findings
WHERE Finding_Status IN ('Open', 'Pending Validation')
""")

attention_count = cursor.fetchone()[0]

print("\nFINDINGS REQUIRING ATTENTION:", attention_count)


# --------------------------------------------------
# 18. EXPORT FINAL GRC REPORT TO CSV
# --------------------------------------------------

cursor.execute("""
SELECT
    Finding_ID,
    Employee_ID,
    System,
    Risk_Classification,
    Finding_Status,
    Evidence_Required,
    Recommended_Action,
    Management_Escalation
FROM GRC_Findings
ORDER BY Finding_ID
""")

final_results = cursor.fetchall()

with open(
    "MediCare_Final_SQL_GRC_Report.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.writer(file)

    writer.writerow([
        "Finding ID",
        "Employee ID",
        "System",
        "Risk Classification",
        "Finding Status",
        "Evidence Required",
        "Recommended Action",
        "Management Escalation"
    ])

    writer.writerows(final_results)

print("\nFinal SQL GRC report exported successfully!")


# --------------------------------------------------
# 19. CLOSE DATABASE CONNECTION
# --------------------------------------------------

connection.close()

print("\nMediCare GRC SQL practical lab completed!")
