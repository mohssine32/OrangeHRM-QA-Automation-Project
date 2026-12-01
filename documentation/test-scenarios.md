# TEST SCENARIOS – OrangeHRM QA Automation

**Project:** OrangeHRM – Functional & Automated Testing  
**Document ID:** TS-001  
**Version:** 1.0  
**Status:** Draft  
**Framework:** Playwright + Pytest  
**Language:** Python

---

## 1. Introduction

This document defines the test scenarios and test cases designed for the OrangeHRM application.

The purpose is to verify the functional behavior, validate business rules, identify potential defects, and ensure the reliability of the application.

## 2. Test Case Structure

Each test case contains the following information:

| Field | Description |
|---|---|
| Test Case ID | Unique identifier |
| Module | Application module |
| Test Scenario | Functionality being tested |
| Test Case | Specific test objective |
| Preconditions | Conditions required before execution |
| Test Data | Data used during testing |
| Test Steps | Actions performed |
| Expected Result | Expected application behavior |
| Priority | High / Medium / Low |
| Actual Result | Observed behavior |
| Status | Not Run / Pass / Fail / Blocked |

## 3. Authentication Test Cases

| ID | Test Scenario | Test Case | Priority |
|---|---|---|---|
| AUTH-001 | User authentication | Login with valid credentials | High |
| AUTH-002 | User authentication | Login with invalid username | High |
| AUTH-003 | User authentication | Login with invalid password | High |
| AUTH-004 | Input validation | Login with empty username | High |
| AUTH-005 | Input validation | Login with empty password | High |
| AUTH-006 | Session management | Logout successfully | High |
| AUTH-007 | Session management | Access protected page after logout | High |

## 4. PIM Test Cases

| ID | Test Scenario | Test Case | Priority |
|---|---|---|---|
| PIM-001 | Employee management | Display employee list | High |
| PIM-002 | Employee search | Search employee by ID | High |
| PIM-003 | Employee search | Search employee by name | Medium |
| PIM-004 | Employee creation | Add employee with valid information | High |
| PIM-005 | Employee creation | Submit employee form with missing required fields | High |
| PIM-006 | Employee modification | Edit employee information | High |
| PIM-007 | Employee deletion | Delete an existing employee | High |
| PIM-008 | Employee search | Search for a non-existing employee | Medium |

## 5. Leave Test Cases

| ID | Test Scenario | Test Case | Priority |
|---|---|---|---|
| LEAVE-001 | Leave management | Display leave list | High |
| LEAVE-002 | Leave application | Submit leave request with valid information | High |
| LEAVE-003 | Leave application | Submit request without leave type | High |
| LEAVE-004 | Date validation | Submit request with invalid date range | High |
| LEAVE-005 | Leave tracking | View submitted leave request | Medium |
| LEAVE-006 | Leave approval | Approve a pending leave request | High |
| LEAVE-007 | Leave approval | Reject a pending leave request | High |
| LEAVE-008 | Leave tracking | Verify leave request status | Medium |

## 6. Test Execution Status

| Status | Description |
|---|---|
| Not Run | Test has not been executed |
| Pass | Actual result matches expected result |
| Fail | Actual result differs from expected result |
| Blocked | Test cannot be executed |

## 7. Test Execution Summary

Execution results will be documented after running the test cases.

Metrics to track:

- Total test cases
- Passed test cases
- Failed test cases
- Blocked test cases
- Pass rate

## 8. Conclusion

These test cases provide the foundation for functional testing and automation of the Authentication, PIM, and Leave modules.

They will be executed using Playwright and Pytest, and execution results will be used to identify defects and evaluate application quality.