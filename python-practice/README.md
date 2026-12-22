# Python QA Automation Practice

## Description

This project demonstrates automated API testing and
business logic testing using Python.

## Technologies

- Python
- Requests
- JSON
- Git and GitHub
- VS Code

## Project Structure

- api-tests/ — Automated REST API tests
- basic-tests/ — Business logic and boundary value tests
- requirements.txt — Python dependencies

## API Test Coverage

| Method | Scenario | Expected Status |
|--------|----------|-----------------|
| GET | Get existing user | 200 |
| GET | Get non-existing post | 404 |
| POST | Create a post | 201 |
| PUT | Update a post | 200 |
| PATCH | Update post title | 200 |
| DELETE | Delete a post | 200 |

## Business Logic Tests

- Discount calculation
- Delivery cost calculation
- Boundary value testing
- Multiple test cases using loops

## Skills Practiced

- REST API testing
- Positive and negative testing
- HTTP status code validation
- JSON response validation
- Nested dictionaries
- Data type validation
- Python assertions
- Boundary value analysis
- Data-driven testing using loops

## How to Run

Open a terminal in the python-practice directory.

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Run an API test

```bash
python api-tests/api_test.py
```

### Run a business logic test

```bash
python basic-tests/delivery_loop.py
```

## Test Environment

API: https://jsonplaceholder.typicode.com

JSONPlaceholder is a mock REST API.
Create, update and delete operations are simulated
and do not permanently change the data.