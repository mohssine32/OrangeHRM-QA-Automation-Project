# BUG REPORTS – OrangeHRM QA Automation

**Project:** OrangeHRM – Functional & Automated Testing  
**Document ID:** BR-001  
**Version:** 1.0  
**Status:** In Progress  
**Testing Framework:** Playwright + Pytest  
**Programming Language:** Python

---

## 1. Introduction

This directory contains the bug reports identified during the functional and automated testing of the OrangeHRM application.

The purpose of bug reporting is to document defects, provide clear reproduction steps, and facilitate communication between QA engineers and developers.

Each confirmed defect is documented in a separate Markdown file.

---

## 2. Scope

Bug reporting covers the following application modules:

| Module | Description |
|---|---|
| Authentication | Login, logout and session management |
| PIM | Employee management and employee information |
| Leave | Leave requests and leave management |

Only defects observed and reproduced during test execution will be documented.

---

## 3. Bug Report Structure

Each bug report must contain the following information:

| Field | Description |
|---|---|
| Bug ID | Unique defect identifier |
| Title | Short and descriptive defect title |
| Module | Application module concerned |
| Severity | Impact of the defect |
| Priority | Urgency of correction |
| Environment | Operating system and browser |
| Preconditions | Conditions required to reproduce the defect |
| Steps to Reproduce | Detailed reproduction steps |
| Expected Result | Expected application behavior |
| Actual Result | Observed application behavior |
| Evidence | Screenshots, videos or logs |
| Status | Current defect status |

---

## 4. Severity Classification

Severity represents the technical impact of a defect on the application.

| Severity | Description |
|---|---|
| Critical | Application or essential functionality is unusable |
| High | Major functionality is significantly affected |
| Medium | Functionality is partially affected |
| Low | Minor issue with limited functional impact |

---

## 5. Priority Classification

Priority represents the urgency with which a defect should be fixed.

| Priority | Description |
|---|---|
| High | Requires immediate attention |
| Medium | Should be fixed in a planned development cycle |
| Low | Can be addressed later |

Severity and priority are evaluated separately.

---

## 6. Bug Lifecycle

The following lifecycle is used to track defects:

| Status | Description |
|---|---|
| New | Defect has been identified and documented |
| Open | Defect has been reviewed and accepted |
| In Progress | Developer is working on the correction |
| Fixed | Developer has implemented a correction |
| Retest | QA engineer is verifying the correction |
| Closed | Defect has been successfully resolved |
| Reopened | Defect still exists after correction |
| Rejected | Reported behavior is not considered a defect |

---

## 7. Bug Reporting Workflow

1. Execute a test case.
2. Compare the actual result with the expected result.
3. Identify and reproduce the unexpected behavior.
4. Collect supporting evidence.
5. Create a unique bug report.
6. Assign severity and priority.
7. Track the defect status.
8. Retest after the correction.
9. Close or reopen the defect based on the retest result.

---

## 8. Naming Convention

Each defect must have a unique identifier.

Format:

`BUG-XXX.md`

Examples:

- BUG-001.md
- BUG-002.md
- BUG-003.md

Bug reports should be organized by detection order.

---

## 9. Evidence Management

Supporting evidence should be collected whenever possible.

Evidence may include:

- Screenshots of unexpected behavior.
- Screen recordings.
- Browser console errors.
- Network or application logs.

Evidence files should follow the same bug identifier.

Example:

```text
bug-reports/
├── README.md
├── BUG-001.md
├── BUG-001.png
├── BUG-002.md
└── BUG-002.png
```

Sensitive information such as passwords and personal employee data must not be included in screenshots or reports.

---

## 10. Bug Report Template

Every confirmed defect must follow the same structure.

A reusable template is available in `BUG-TEMPLATE.md`.

---

## 11. Conclusion

This bug reporting process ensures that defects identified during OrangeHRM testing are documented consistently and can be reproduced and tracked.

It contributes to improving application quality and demonstrates a structured QA defect management approach.