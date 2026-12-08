# Python API Automation Framework

A reusable API automation framework built using **Python, Pytest, and Requests** to automate REST API testing. This project uses the Restful Booker API to demonstrate functional, negative, authentication, CRUD, response validation, and performance testing.

## Key Features

- **Pytest:** Test execution, fixtures, parameterization, and markers.
- **Requests:** HTTP API communication.
- **Page-independent API architecture:** Reusable API classes for HTTP operations.
- **Environment configuration:** QA and UAT environment selection through YAML configuration.
- **Authentication:** Token-based authentication and authorization testing.
- **Dynamic test data:** Faker integration for generating random booking data.
- **Data-driven testing:** External JSON test data.
- **Response validation:** Custom reusable response assertions.
- **Schema validation:** JSON Schema validation.
- **Negative testing:** Invalid inputs, missing fields, and boundary-value testing.
- **Performance testing:** Sequential and concurrent API requests.
- **Logging:** Request, response, status code, and execution-time logging.
- **Parallel execution:** Run tests using multiple workers with pytest-xdist.
- **Test reporting:** HTML reports and Allure reports.
- **Retry mechanism:** Rerun failed tests using pytest-rerunfailures.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pytest | Test framework |
| Requests | API communication |
| Faker | Dynamic test data |
| PyYAML | Configuration management |
| JSON Schema | Response schema validation |
| pytest-xdist | Parallel execution |
| pytest-html | HTML reporting |
| Allure | Test reporting |
| Git | Version control |

## Project Structure

```text
Pytest-API-Automation/
│
├── api/
│   ├── __init__.py
│   ├── base_api.py
│   ├── auth_api.py
│   └── booking_api.py
│
├── config/
│   ├── __init__.py
│   ├── config.yaml
│   └── settings.py
│
├── schemas/
│   └── booking_schema.json
│
├── test_data/
│   └── booking_data.json
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   │
│   ├── auth/
│   │   ├── __init__.py
│   │   └── test_auth.py
│   │
│   └── booking/
│       ├── __init__.py
│       ├── test_get_booking.py
│       ├── test_create_booking.py
│       ├── test_update_booking.py
│       ├── test_delete_booking.py
│       ├── test_booking_api.py
│       ├── test_authenticated_booking.py
│       ├── test_negative_booking.py
│       ├── test_end_to_end_crud.py
│       ├── test_response_validation.py
│       ├── test_custom_assertions.py
│       ├── test_schema_validation.py
│       ├── test_api_performance.py
│       └── test_concurrent_performance.py
│
├── utils/
│   ├── __init__.py
│   ├── logger.py
│   ├── data_reader.py
│   ├── response_validator.py
│   ├── schema_validator.py
│   └── fake_data.py
│
├── reports/
├── logs/
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md
```

## Application Under Test

**Restful Booker API**

Base URL: https://restful-booker.herokuapp.com

API documentation: https://restful-booker.herokuapp.com/apidoc/index.html

The framework automates the following API operations:

- Authentication and token generation
- Get all bookings
- Get booking by ID
- Create booking
- Update booking using PUT
- Partial update using PATCH
- Delete booking

## Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### 2. Navigate to the project

```bash
cd Pytest-API-Automation
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Test Execution

### Run all test cases

```bash
python -m pytest
```

### Run tests in parallel with four workers

```bash
python -m pytest -n 4
```

### Run a specific test folder

```bash
python -m pytest tests/booking/
```

### Run smoke tests

```bash
python -m pytest -m smoke
```

### Run regression tests

```bash
python -m pytest -m regression
```

### Run a specific test file

```bash
python -m pytest tests/booking/test_create_booking.py
```

## Environment Configuration

The framework supports QA and UAT environments.

The default environment is configured in `config/config.yaml`.

To execute tests in QA:

```powershell
$env:ENV="qa"
python -m pytest -n 4
```

To execute tests in UAT:

```powershell
$env:ENV="uat"
python -m pytest -n 4
```

The framework also supports environment variables for credentials:

```powershell
$env:API_USERNAME="your_username"
$env:API_PASSWORD="your_password"
```

## Test Reports

### HTML Report

The HTML report is generated automatically after test execution.

```text
reports/report.html
```

Open the report in a browser to review test results.

### Allure Report

Allure results are generated in:

```text
results/allure-results/
```

To open the Allure report:

```bash
allure serve results/allure-results
```

## Logging

Execution logs are stored in:

```text
logs/api_automation.log
```

Logs include:
- API request method and URL
- Request timeout
- Response status code
- Response execution time
- API request errors

## Framework Highlights

This project demonstrates practical API automation concepts:

1. Reusable API request methods.
2. Pytest fixtures and parameterization.
3. Token-based authentication.
4. CRUD workflow automation.
5. Positive and negative testing.
6. Dynamic test data generation.
7. Custom response validation.
8. JSON Schema validation.
9. Sequential and concurrent performance testing.
10. Parallel test execution and reporting.

## Author

**Kunal Nawade**

Python | Pytest | API Automation | REST API Testing | QA Automation Engineering
