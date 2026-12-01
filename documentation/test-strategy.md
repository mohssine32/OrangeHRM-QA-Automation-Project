# TEST STRATEGY
## OrangeHRM – QA Automation Project

| Document Information | Details |
|---|---|
| Project Name | OrangeHRM QA Automation |
| Application Under Test | OrangeHRM Open Source Demo |
| Document Type | Test Strategy |
| Version | 1.0 |
| Status | Draft |
| Author | QA Automation Engineer |
| Date | November 2026 |

---

## 1. Introduction

### 1.1 Project Overview

This project aims to assess the functional quality and reliability of the OrangeHRM application through manual and automated testing.

OrangeHRM is a Human Resource Management System (HRMS) that provides employee management, authentication, and leave management functionalities.

The project focuses on designing and implementing a structured QA automation framework using Python, Playwright, and Pytest.

### 1.2 Purpose

The purpose of this test strategy is to define the overall testing approach, scope, tools, resources, and quality objectives for the OrangeHRM QA Automation project.

It serves as a reference document for planning, designing, executing, and reporting testing activities.

## 2. Test Objectives

The main objectives are:

- Verify that selected application functionalities behave as expected.
- Identify functional defects and unexpected application behaviors.
- Validate positive and negative user scenarios.
- Verify API responses and error handling where applicable.
- Automate repetitive test scenarios.
- Detect regressions through automated test execution.
- Provide reliable test reports and documented evidence.

## 3. Test Scope

### 3.1 In Scope

The project covers three main functional modules.

#### A. Authentication

- Valid user login.
- Invalid login attempts.
- Empty required fields.
- Logout functionality.
- Authentication error handling.

#### B. PIM – Personnel Information Management

- Display employee records.
- Add a new employee.
- Search for an employee.
- Edit employee information.
- Validate mandatory fields and input handling.

#### C. Leave Management

- Display leave requests.
- Submit a leave request.
- Verify leave request status.
- Validate leave request information.
- Verify relevant user permissions.

### 3.2 Out of Scope

- Performance and load testing.
- Security penetration testing.
- Production environment testing.
- Mobile application testing.
- Full coverage of all OrangeHRM modules.
- Features unavailable or restricted in the public demo environment.

## 4. Test Approach

A combination of manual testing and automated testing will be used.

### 4.1 Functional Testing

Verify that application functionalities comply with their expected behavior.

### 4.2 Positive Testing

Verify that the application works correctly with valid input data.

### 4.3 Negative Testing

Verify that the application handles invalid, incomplete, or unexpected data correctly.

### 4.4 End-to-End Testing

Automate complete user workflows using Playwright with Python and Pytest.

Examples:

- Login and access the dashboard.
- Add an employee and verify the saved information.
- Submit a leave request and verify its status.

### 4.5 API Testing

Validate selected API endpoints when accessible and authorized.

Checks include:

- HTTP status codes.
- Response structure.
- Response data.
- Error handling.
- Input validation.

### 4.6 Regression Testing

Re-execute previously validated automated tests to detect unexpected changes in existing functionality.

## 5. Test Environment

| Component | Configuration |
|---|---|
| Application | OrangeHRM Demo |
| Environment | Public Demo |
| Operating System | Windows |
| Browser | Chromium |
| Runtime | Python |
| Automation Framework | Playwright |
| Test Framework | Pytest |
| Programming Language | Python |
| Version Control | Git / GitHub |

Application URL: https://opensource-demo.orangehrmlive.com/

## 6. Testing Tools

| Tool | Purpose |
|---|---|
| Playwright | UI and E2E automation |
| Python | Test scripting |
| Pytest | Test execution and organization |
| Postman | Exploratory API testing |
| Git | Version control |
| GitHub | Source code management |
| GitHub Actions | Continuous Integration |
| Pytest HTML Report | Test execution reporting |

## 7. Test Data Management

Test data will be prepared to cover different application scenarios.

The following data categories will be considered:

- Valid and invalid login credentials.
- Valid employee information.
- Missing or invalid employee information.
- Valid and invalid leave request data.
- Existing and non-existing employee records.

Only fictitious test data will be used.

Sensitive credentials will not be committed to the Git repository.

## 8. Defect Management

Identified defects will be documented using structured bug reports.

Each defect report should contain:

- Defect ID.
- Defect title.
- Description.
- Preconditions.
- Steps to reproduce.
- Expected result.
- Actual result.
- Severity.
- Priority.
- Evidence (screenshots or traces).
- Current status.

Defects will be classified according to their impact on application functionality.

## 9. Entry and Exit Criteria

### 9.1 Entry Criteria

Testing can begin when:

- The application is accessible.
- The selected modules have been explored.
- The test scope has been defined.
- Test scenarios and test cases are documented.
- The test environment is available.

Automated execution additionally requires a configured Python, Pytest, and Playwright environment.

### 9.2 Exit Criteria

Testing activities can be considered complete when:

- All planned test cases have been executed or their blocked status documented.
- Test results have been recorded.
- Critical defects have been reported.
- Automated test reports have been generated.
- Remaining limitations and known defects have been documented.

## 10. Risks and Constraints

| Risk | Potential Impact | Mitigation |
|---|---|---|
| Demo environment unavailable | Test execution blocked | Retry later and document downtime |
| Shared demo data | Inconsistent test results | Use unique test data |
| Application updates | Automated tests may fail | Maintain selectors and test scripts |
| Restricted permissions | Some scenarios unavailable | Document access limitations |
| Network instability | Intermittent test failures | Use appropriate waits and retries |

## 11. Test Deliverables

1. Test Strategy.
2. Test Plan.
3. Functional Analysis.
4. Test Scenarios.
5. Test Cases.
6. Bug Reports.
7. Playwright Automation Framework.
8. Automated Test Scripts.
9. Test Execution Reports.
10. GitHub Actions CI Pipeline.

## 12. Automation Strategy

Playwright with Python and Pytest will be used to implement the automated test framework.

The automation framework will follow the Page Object Model (POM) design pattern to improve maintainability, reusability, and separation of concerns.

Automated tests will be organized by functional module:

- Authentication.
- PIM – Employee Management.
- Leave Management.

Each page will have a dedicated Page Object class containing its main locators and interactions.

Pytest fixtures will be used to manage browser initialization, page setup, and test configuration.

GitHub Actions will execute the automated test suite on configured push and pull request events.

Test execution reports and relevant failure evidence will be retained as CI artifacts.

## 13. Quality Objectives

The project aims to achieve the following quality objectives:

- Cover all selected critical user workflows.
- Automate the most important regression scenarios.
- Ensure test scripts are maintainable and reusable.
- Provide traceability between requirements, test cases, and defects.
- Generate clear and reproducible test reports.

These objectives will be evaluated during test execution and project review.

---

**End of Document**

**Document Status:** Draft – Subject to review and validation after application exploration.