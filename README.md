# OrangeHRM – QA Automation Project

## 1. Project Overview

This project aims to evaluate the functional quality and reliability of the OrangeHRM application through manual testing and automated testing.

OrangeHRM is an open-source Human Resource Management System (HRMS) that provides employee management, authentication, and leave management functionalities.

The project focuses on designing and implementing a maintainable test automation framework using **Python, Playwright, and Pytest**.

**Application Under Test:** [OrangeHRM Demo](https://opensource-demo.orangehrmlive.com/)

## 2. Project Objectives

The main objectives of this project are:

- Analyze and understand the application's functional requirements.
- Design functional test scenarios and test cases.
- Perform manual functional testing.
- Automate critical user workflows.
- Identify, document, and track application defects.
- Implement a maintainable automation framework using the Page Object Model (POM).
- Generate test execution reports.
- Prepare the automation framework for Continuous Integration (CI).

## 3. Application Modules Under Test

The project focuses on three main functional modules.

| Module | Testing Scope |
|---|---|
| Authentication | Login, invalid credentials, required fields, logout |
| PIM | Display, add, search, and edit employee records |
| Leave Management | Display, submit, and verify leave requests |

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Playwright | Browser automation |
| Pytest | Test execution and organization |
| Page Object Model (POM) | Automation framework design pattern |
| Git | Version control |
| GitHub | Source code management |
| Postman | Exploratory API testing |
| GitHub Actions | Continuous Integration |

## 5. Project Architecture

```text
OrangeHRM-QA-Automation/
│
├── docs/
│   ├── test-strategy.md
│   ├── test-plan.md
│   ├── functional-analysis.md
│   └── test-scenarios.md
│
├── test-cases/
│   └── test-cases.xlsx
│
├── bug-reports/
│   ├── README.md
│   └── BUG-TEMPLATE.md
│
├── automation/
│   ├── tests/
│   │   ├── test_auth.py
│   │   ├── test_pim.py
│   │   └── test_leave.py
│   │
│   ├── pages/
│   │   ├── login_page.py
│   │   ├── employee_page.py
│   │   └── leave_page.py
│   │
│   └── conftest.py
│
├── reports/
│
├── requirements.txt
├── pytest.ini
├── .gitignore
└── README.md
```

## 6. Project Documentation

The `docs/` directory contains the main QA documentation:

| Document | Description |
|---|---|
| test-strategy.md | Defines the overall testing approach |
| test-plan.md | Defines testing activities, resources, and schedule |
| functional-analysis.md | Describes application functionalities and business rules |
| test-scenarios.md | Defines high-level test scenarios |

The `test-cases/` directory contains detailed test cases and expected results.

The `bug-reports/` directory contains documented defects and bug report templates.

## 7. Installation and Setup

### Prerequisites

Before running the project, make sure you have installed:

- Python 3.10 or higher
- Git
- Visual Studio Code (recommended)

### Step 1: Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### Step 2: Navigate to the project directory

```bash
cd OrangeHRM-QA-Automation
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the virtual environment

**Windows:**

```bash
.venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Install Playwright browsers

```bash
playwright install chromium
```

## 8. Running Automated Tests

Execute all automated tests:

```bash
pytest
```

Run authentication tests:

```bash
pytest automation/tests/test_auth.py
```

Run PIM tests:

```bash
pytest automation/tests/test_pim.py
```

Run Leave Management