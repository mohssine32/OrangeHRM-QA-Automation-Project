# Authentication – Test Cases

## TC-AUTH-001: Verify Login with Valid Credentials

| Field | Details |
|---|---|
| Test Case ID | TC-AUTH-001 |
| Module | Authentication |
| Test Scenario ID | TS-AUTH-01 |
| Test Case Title | Verify login with valid credentials |
| Test Type | Functional Testing |
| Priority | High |
| Test Level | System Testing |
| Test Technique | Positive Testing |
| Status | Not Executed |

### 1. Objective

Verify that a user can successfully log in to the OrangeHRM application using valid credentials.

### 2. Preconditions

- The OrangeHRM application is accessible.
- The user has valid login credentials.
- The user is not already authenticated.
- The login page is displayed.

### 3. Test Data

| Field | Value |
|---|---|
| Username | Valid username |
| Password | Valid password |

*Note: Use the credentials provided by the demo application. Do not commit sensitive credentials to the repository.*

### 4. Test Steps

| Step | Action | Expected Result |
|---|---|---|
| 1 | Open the OrangeHRM application URL. | The login page is displayed. |
| 2 | Enter a valid username. | The username is entered successfully. |
| 3 | Enter a valid password. | The password is entered successfully and remains masked. |
| 4 | Click on the Login button. | The application processes the authentication request. |
| 5 | Verify the resulting page. | The user is redirected to the Dashboard. |
| 6 | Verify the page header or dashboard content. | The Dashboard is displayed correctly. |

### 5. Expected Result

The application should authenticate the user successfully and redirect them to the Dashboard.

The user should be able to access the application according to their assigned permissions.

### 6. Actual Result

The user was successfully authenticated and redirected to the Dashboard. The Dashboard was displayed correctly.

### 7. Execution Result

| Field | Result |
|---|---|
| Execution Status | pass |
| Executed By | QA Tester |
| Execution Date | December 2, 2026 |
| Evidence | Pending |

### 8. Related Test Scenario

TS-AUTH-01 – Verify successful login using valid credentials.

# Authentication – Test Cases

## TC-AUTH-002: Verify Login with Invalid Password

**Test Case ID:** TC-AUTH-002  
**Module:** Authentication  
**Test Type:** Functional Testing / Negative Testing  
**Priority:** High  
**Status:** Not Executed

### 1. Objective

Verify that the application prevents a user from logging in when an invalid password is entered.

### 2. Preconditions

- OrangeHRM application is accessible.
- The login page is displayed.
- A valid username is available.
- The user is not authenticated.

### 3. Test Data

| Field | Value |
|---|---|
| Username | Admin |
| Password | InvalidPassword123 |

### 4. Test Steps

| Step | Action |
|---|---|
| 1 | Open the OrangeHRM login page. |
| 2 | Enter a valid username. |
| 3 | Enter an invalid password. |
| 4 | Click on the Login button. |
| 5 | Observe the application response. |

### 5. Expected Result

- The user should not be authenticated.
- The application should display an error message indicating invalid credentials.
- The user should remain on the login page.

### 6. Actual Result

THE user was unable to log in to the application an "invalid credetial" erreur message was displayed

### 7. Execution Result

| Field | Result |
|---|---|
| Execution Status |  Executed |
| Test Result | Fail |
| Executed By | QA Tester |
| Execution Date | 2026-12-02 |
| Evidence | Screenshot of the error message |

---

## TC-AUTH-003: Verify Login with Invalid Username

**Test Case ID:** TC-AUTH-003  
**Module:** Authentication  
**Test Type:** Functional Testing / Negative Testing  
**Priority:** High  
**Status:** Not Executed

### 1. Objective

Verify that the application prevents a user from logging in when an invalid username is entered.

### 2. Preconditions

- OrangeHRM application is accessible.
- The login page is displayed.
- The user is not authenticated.

### 3. Test Data

| Field | Value |
|---|---|
| Username | InvalidUser123 |
| Password | admin123 |

### 4. Test Steps

| Step | Action |
|---|---|
| 1 | Open the OrangeHRM login page. |
| 2 | Enter an invalid username. |
| 3 | Enter a password. |
| 4 | Click on the Login button. |
| 5 | Observe the application response. |

### 5. Expected Result

- The user should not be authenticated.
- The application should display an error message indicating invalid credentials.
- The user should remain on the login page.

### 6. Actual Result

the user was unable to log into the application and an erreur message was displayed "invalid credential"
### 7. Execution Result

| Field | Result |
|---|---|
| Execution Status |  Executed |
| Test Result | Fail |
| Executed By | QA Tester |
| Execution Date | 02/12/2026 |
| Evidence | Screenshot of the error message |

---

## TC-AUTH-004: Verify Login with Empty Fields

**Test Case ID:** TC-AUTH-004  
**Module:** Authentication  
**Test Type:** Functional Testing / Negative Testing  
**Priority:** High  
**Status:** Not Executed

### 1. Objective

Verify that the application prevents login when the username and password fields are empty.

### 2. Preconditions

- OrangeHRM application is accessible.
- The login page is displayed.
- The user is not authenticated.

### 3. Test Data

| Field | Value |
|---|---|
| Username | Empty |
| Password | Empty |

### 4. Test Steps

| Step | Action |
|---|---|
| 1 | Open the OrangeHRM login page. |
| 2 | Leave the username field empty. |
| 3 | Leave the password field empty. |
| 4 | Click on the Login button. |
| 5 | Observe the validation messages. |

### 5. Expected Result

- The application should prevent the login attempt.
- Required-field validation messages should be displayed.
- The user should remain on the login page.

### 6. Actual Result

the user is field to log into the application erreur message was displayed "invalid credential" and required useraname and password

### 7. Execution Result

| Field | Result |
|---|---|
| Execution Status | Executed |
| Test Result | Fail |
| Executed By | QA Tester |
| Execution Date | To be completed |
| Evidence | Screenshot showing the validation messages |

---

## TC-AUTH-005: Verify Logout Successfully

**Test Case ID:** TC-AUTH-005  
**Module:** Authentication  
**Test Type:** Functional Testing / Positive Testing  
**Priority:** High  
**Status:** Not Executed

### 1. Objective

Verify that an authenticated user can successfully log out of the OrangeHRM application.

### 2. Preconditions

- OrangeHRM application is accessible.
- The user has valid login credentials.
- The user is successfully authenticated.
- The Dashboard is displayed.

### 3. Test Data

| Field | Value |
|---|---|
| Username | Admin |
| Password | Valid password |

### 4. Test Steps

| Step | Action |
|---|---|
| 1 | Log in to the OrangeHRM application using valid credentials. |
| 2 | Verify that the Dashboard is displayed. |
| 3 | Click on the user profile icon. |
| 4 | Select the Logout option. |
| 5 | Observe the application response. |

### 5. Expected Result

- The user should be successfully logged out.
- The application should redirect the user to the login page.
- The user should no longer have access to authenticated pages without logging in again.

### 6. Actual Result

after click on logout aption the user is automatically logout 
### 7. Execution Result

| Field | Result |
|---|---|
| Execution Status |  Executed |
| test result | pass |
| Executed By | QA Tester |
| Execution Date | To be completed |
| Evidence | Screenshot of the login page after logout |