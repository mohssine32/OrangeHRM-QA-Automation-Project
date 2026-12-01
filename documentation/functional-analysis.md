# FUNCTIONAL ANALYSIS – OrangeHRM QA Automation

**Project:** OrangeHRM – Functional & Automated Testing  
**Document ID:** FA-001  
**Version:** 1.0  
**Status:** Draft  
**Application:** OrangeHRM Demo  
**Testing Framework:** Playwright + Pytest  
**Programming Language:** Python  

---

## 1. Introduction

### 1.1 Purpose

This document describes the functional analysis of the OrangeHRM application within the scope of the QA Automation project.

The objective is to understand the application's main functionalities, identify business rules, analyze user interactions, and define the expected behavior before designing and executing test scenarios.

### 1.2 Application Overview

OrangeHRM is a Human Resource Management System (HRMS) that allows organizations to manage employee information, user authentication, and employee leave requests.

### 1.3 Scope of Analysis

The functional analysis focuses on three main modules:

| Module | Description |
|---|---|
| Authentication | User login and logout |
| PIM | Personal Information Management and employee records |
| Leave | Leave management and leave requests |

Other application modules are outside the scope of this project.

---

## 2. Authentication Module

### 2.1 Functional Description

The Authentication module allows users to access the OrangeHRM application using their login credentials.

Users must provide a valid username and password to access the system.

### 2.2 Main Functionalities

- Access the login page.
- Enter username and password.
- Submit login credentials.
- Authenticate users.
- Display an error message when authentication fails.
- Log out from the application.

### 2.3 Input Fields

| Field | Type | Description |
|---|---|---|
| Username | Text | User login identifier |
| Password | Password | User authentication password |

### 2.4 Business Rules

- Both username and password are required.
- Users must provide valid credentials.
- Invalid credentials must not grant access.
- Successful authentication redirects the user to the Dashboard.
- Logging out terminates the current authenticated session.

### 2.5 Expected Functional Behavior

| Action | Expected Result |
|---|---|
| Enter valid credentials | Redirect to Dashboard |
| Enter invalid username | Authentication fails |
| Enter invalid password | Authentication fails |
| Submit empty credentials | Required field validation |
| Click Logout | User is redirected to login page |

---

## 3. PIM Module – Personal Information Management

### 3.1 Functional Description

The PIM module allows authorized users to manage employee information within the organization.

It provides functionality for creating, viewing, searching, editing, and deleting employee records, depending on the user's permissions.

### 3.2 Main Functionalities

- Access the PIM module.
- Display the employee list.
- Search for employees.
- Add a new employee.
- View employee details.
- Edit employee information.
- Delete an employee record.

### 3.3 Employee Information

The employee information may include:

| Field | Description |
|---|---|
| First Name | Employee's first name |
| Middle Name | Employee's middle name |
| Last Name | Employee's last name |
| Employee ID | Unique employee identifier |
| Employee Status | Current employment status |
| Nationality | Employee nationality |
| Date of Birth | Employee date of birth |

The available fields depend on the employee form and the selected section of the application.

### 3.4 Business Rules

- Employee records must contain the required information.
- Employee IDs must respect the application's uniqueness constraints.
- Users must have the appropriate permissions to manage employee records.
- Employee information must be saved after a successful submission.
- Search results must correspond to the entered search criteria.
- Deletion must remove the selected employee record from the employee list.

### 3.5 Expected Functional Behavior

| Action | Expected Result |
|---|---|
| Open PIM | Employee management page is displayed |
| Display employee list | Existing employees are displayed |
| Search employee | Matching employee records are displayed |
| Add employee with valid data | Employee record is created |
| Submit missing required fields | Validation messages are displayed |
| Edit employee information | Updated information is saved |
| Delete employee | Selected record is removed |

---

## 4. Leave Module – Leave Management

### 4.1 Functional Description

The Leave module allows employees and authorized HR users to manage leave requests.

Depending on the user's role and permissions, users can apply for leave, view leave requests, and approve or reject requests.

### 4.2 Main Functionalities

- Access the Leave module.
- View leave requests.
- Apply for leave.
- Select a leave type.
- Select the start and end dates.
- Add comments to a leave request.
- Submit a leave request.
- View the status of leave requests.
- Approve or reject leave requests, depending on permissions.

### 4.3 Leave Request Information

| Field | Description |
|---|---|
| Employee | Employee submitting the request |
| Leave Type | Type of requested leave |
| From Date | Leave starting date |
| To Date | Leave ending date |
| Duration | Total requested leave duration |
| Comments | Additional information |
| Status | Current request status |

### 4.4 Business Rules

- A leave type must be selected.
- Start and end dates must be valid.
- The end date must not be earlier than the start date.
- Required information must be provided before submitting a request.
- A submitted request must be recorded in the system.
- Leave requests must have an appropriate status.
- Only authorized users can approve or reject leave requests.

### 4.5 Expected Functional Behavior

| Action | Expected Result |
|---|---|
| Open Leave module | Leave management page is displayed |
| Open Apply | Leave request form is displayed |
| Submit valid leave request | Request is successfully submitted |
| Submit without leave type | Validation message is displayed |
| Select invalid date range | Invalid date range is rejected |
| View leave requests | Existing requests are displayed |
| Approve a request | Request status changes to Approved |
| Reject a request | Request status changes to Rejected |

---

## 5. User Roles and Permissions

The application's behavior depends on the authenticated user's role and permissions.

| Role | Main Responsibilities |
|---|---|
| Admin | Manage system users and authorized HR operations |
| ESS (Employee Self-Service) | Access personal information and submit leave requests |
| Supervisor | Manage and review employee requests, depending on permissions |

The actual permissions must be verified against the configured OrangeHRM demo accounts.

---

## 6. Functional Dependencies

The three modules have functional dependencies:

1. Authentication is required to access protected application modules.
2. PIM provides employee information used by other HR modules.
3. Leave uses employee records to associate leave requests with employees.
4. User roles and permissions determine which operations are available.

---

## 7. Out of Scope

The following modules are excluded from this QA project:

- Dashboard (except as a post-login destination).
- Admin module (except where necessary to understand permissions).
- Recruitment.
- Performance.
- Time.
- Directory.
- Maintenance.

---

## 8. Assumptions and Limitations

- Testing will be performed on the OrangeHRM demo application.
- Available features may depend on the demo environment.
- User permissions may differ between test accounts.
- Some operations may be restricted by demo data or application configuration.
- Functional behavior must be confirmed through direct application exploration before test automation.

---

## 9. Conclusion

This functional analysis establishes the scope and expected behavior of the three selected OrangeHRM modules: Authentication, PIM, and Leave.

It provides the foundation for designing detailed test scenarios, identifying test data, and implementing automated functional tests using Playwright and Pytest.