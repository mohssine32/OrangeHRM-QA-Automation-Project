# TEST PLAN – OrangeHRM QA Automation

**Project:** OrangeHRM – Functional & Automated Testing  
**Document ID:** TP-001  
**Version:** 1.0  
**Status:** Draft  
**Testing Framework:** Playwright + Pytest  
**Programming Language:** Python  
**Application:** OrangeHRM Demo  
**Test Type:** Functional Testing & Automated Testing

---

## 1. Introduction

This document defines the test plan for the OrangeHRM application.

The purpose of this project is to evaluate the functional behavior of three important modules of OrangeHRM through manual test design and automated testing.

The tests will focus on verifying that the application's main functionalities work correctly, that user inputs are properly validated, and that expected business rules are respected.

The automation will be implemented using Python, Playwright and Pytest.

## 2. Test Objectives

The main objectives are:

- Verify that users can authenticate securely.
- Verify employee management functionalities.
- Verify leave management functionalities.
- Identify functional defects and unexpected behaviors.
- Validate input fields and error messages.
- Automate repetitive functional test scenarios.
- Generate test execution reports.

## 3. Scope of Testing

### 3.1 In Scope

The following modules are included in this testing project.

#### Module 1: Authentication

**Priority:** High

| ID | Test Scenario | Expected Result |
|---|---|---|
| AUTH-01 | Login with valid credentials | User successfully accesses the dashboard |
| AUTH-02 | Login with invalid credentials | An appropriate error message is displayed |
| AUTH-03 | Login with empty fields | Required field validation is displayed |
| AUTH-04 | Logout | User is redirected to the login page |

#### Module 2: PIM – Employee Management

**Priority:** High

| ID | Test Scenario | Expected Result |
|---|---|---|
| PIM-01 | Add a new employee with valid information | Employee is successfully created |
| PIM-02 | Search for an existing employee | Correct employee is displayed |
| PIM-03 | Edit employee information | Employee information is successfully updated |
| PIM-04 | Submit employee form with invalid or missing data | Appropriate validation messages are displayed |

#### Module 3: Leave – Leave Management

**Priority:** Medium

| ID | Test Scenario | Expected Result |
|---|---|---|
| LEAVE-01 | View leave requests | Leave requests are displayed |
| LEAVE-02 | Submit a leave request | Leave request is successfully submitted when eligible |
| LEAVE-03 | Check leave request status | Correct request status is displayed |
| LEAVE-04 | Validate leave request fields | Required fields and business rules are enforced |

### 3.2 Out of Scope

The following areas are excluded from this project:

- Payroll management.
- Recruitment management.
- Performance management.
- Time and attendance management.
- Security penetration testing.
- Load and performance testing.
- Cross-browser compatibility beyond the selected test browsers.

## 4. Test Approach and Strategy

The project will use a combination of functional testing and automated testing.

### 4.1 Functional Testing

Functional testing will verify that each feature behaves according to its expected requirements.

The following techniques will be used:

- Positive testing: verify valid user actions.
- Negative testing: verify invalid user actions.
- Boundary and input validation testing.
- Business rule validation.
- End-to-end workflow testing.

### 4.2 Automated Testing

Automated tests will be developed using:

| Tool | Purpose |
|---|---|
| Python | Programming language |
| Playwright | Browser automation |
| Pytest | Test execution and organization |
| Pytest-HTML | HTML test reports |
| Git | Version control |
| GitHub Actions | Continuous Integration |

Automation will focus on critical and repetitive test scenarios.

## 5. Test Environment

| Component | Configuration |
|---|---|
| Application | OrangeHRM Demo |
| Operating System | Windows 11 |
| Browser | Chromium |
| Language | Python 3 |
| Automation Framework | Playwright |
| Test Framework | Pytest |
| IDE | Visual Studio Code |
| Version Control | Git / GitHub |

**Test Environment URL:** https://opensource-demo.orangehrmlive.com/

## 6. Test Data Management

Test data will be prepared before test execution.

Examples:

- Valid and invalid login credentials.
- Unique employee first and last names.
- Employee IDs.
- Valid and invalid leave dates.
- Available leave types.

Sensitive or production data will not be used.

Where possible, automated tests will create their own test data and clean it up after execution.

## 7. Entry Criteria

Testing can begin when:

- The OrangeHRM application is accessible.
- The test environment is available.
- The test scenarios have been documented.
- The automation environment is configured.
- Required test credentials are available.

## 8. Exit Criteria

Testing can be considered complete when:

- All planned test scenarios have been executed.
- All critical test cases have passed or have documented failures.
- Blocking defects have been identified and reported.
- Test execution results have been documented.
- An automation report has been generated.

## 9. Defect Management

Any unexpected behavior will be documented as a defect.

Each defect report should contain:

- Defect ID.
- Title.
- Module concerned.
- Environment.
- Preconditions.
- Steps to reproduce.
- Expected result.
- Actual result.
- Severity.
- Priority.
- Screenshot or supporting evidence.

## 10. Risks and Mitigation

| Risk | Mitigation |
|---|---|
| Demo application becomes unavailable | Retry execution later |
| Test data is modified by other users | Generate unique test data |
| UI changes break automation | Use stable locators |
| Test execution is unstable | Use explicit waits and reliable assertions |
| Leave workflow depends on permissions or available balance | Prepare appropriate user permissions and test data |

## 11. Deliverables

The following deliverables will be produced:

1. Test Plan.
2. Test Strategy.
3. Test Scenarios.
4. Detailed Test Cases.
5. Automated test scripts.
6. Defect reports.
7. Test execution reports.
8. GitHub repository containing the project.

## 12. Test Schedule

| Phase | Activity |
|---|---|
| Phase 1 | Application exploration and requirements analysis |
| Phase 2 | Test Plan and Test Strategy documentation |
| Phase 3 | Test scenarios and test cases design |
| Phase 4 | Python and Playwright environment setup |
| Phase 5 | Authentication automation |
| Phase 6 | PIM automation |
| Phase 7 | Leave automation |
| Phase 8 | Test execution, defect reporting and final report |

## 13. Approval

**Prepared by:** QA Automation Engineer  
**Project:** OrangeHRM QA Automation  
**Document Version:** 1.0