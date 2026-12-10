# Third-Party Vendor Risk Assessment – NorthStar Health Technologies

## Project Overview
This independent GRC portfolio project demonstrates a practical third-party risk assessment for a fictional healthcare technology vendor providing a cloud-based patient scheduling and records platform.

The assessment focuses on reviewing vendor evidence, evaluating identity and access management controls, documenting gaps, and supporting a risk-based onboarding decision.

## Assessment Scope
- Multi-factor authentication (MFA) coverage
- Service-account governance
- Quarterly user access reviews
- Employee termination and access removal
- SOC 2 Type II access-management exceptions
- Evidence validation and remediation tracking

## Key Findings
The assessment identified three high-priority findings:

1. **Delayed Termination Access Removal:** One of three sampled accounts remained active for two days after the employee's termination.
2. **Access Review Remediation:** Five excessive permissions were identified during the Q3 review, but system-generated evidence of removal was not provided.
3. **Service-Account Governance:** Fifteen service accounts were listed without MFA; supporting inventory, ownership, approved exceptions, and compensating-control evidence were not available.

Positive evidence included reported MFA coverage for all 180 standard employee accounts and 12 production administrator accounts, along with completion and approval of the Q3 access review.

## Risk Assessment & Recommendation
The preliminary overall vendor risk rating was **High**, based on the sensitivity of patient information, service criticality, and unresolved access-management evidence gaps.

Conditional onboarding may be considered. However, production access to patient information should remain restricted until critical safeguards are validated and outstanding risks are addressed or formally accepted by authorized owners.

## Deliverables
- Executive Summary
- Vendor Evidence Tracker
- Control Assessment
- Findings & Remediation Tracker
- Third-Party Risk Register
- Vendor Risk Assessment Report

## Skills Demonstrated
- Third-party risk assessment
- Evidence review and validation
- Identity and access management (IAM) control assessment
- Risk identification and prioritization
- Findings documentation
- Remediation planning
- Risk-based vendor onboarding recommendations

## Project Disclosure
This is a fictional, independent portfolio exercise created to demonstrate practical GRC assessment skills. NorthStar Health Technologies, its evidence package, findings, and remediation statements are simulated. No actual vendor, production systems, employees, SOC 2 report, or patient information were reviewed.

This project is not a paid client engagement, formal audit, certification, or compliance opinion.
