# API Testing with Postman

## Description

This project demonstrates API testing using Postman
and the JSONPlaceholder REST API.

## Tools

- Postman
- JavaScript
- JSONPlaceholder API
- Collection Runner

## Test Coverage

| Method | Scenario | Tests |
|--------|----------|-------|
| GET | Get existing user | 3 |
| POST | Create a post | 3 |
| GET | Get non-existing post | 2 |
| PUT | Update a post | 5 |
| PATCH | Update post title | 5 |
| DELETE | Delete a post | 3 |

## Test Results

- Total requests: 6
- Total tests: 21
- Passed: 21
- Failed: 0
- Success rate: 100%

## Skills Practiced

- REST API testing
- HTTP status code validation
- JSON response validation
- Data type validation
- Positive and negative testing
- Automated API checks
- Collection Runner

## How to Run

1. Download the collection JSON file.
2. Open Postman.
3. Import the collection.
4. Open Collection Runner.
5. Run all requests with one iteration.

## Notes

JSONPlaceholder is a mock REST API.
Create, update and delete operations are simulated
and do not permanently change the data.

## Test Execution Screenshots

### Collection Runner Results

![Test Results Part 1](screenshots/runner-results-1.png)

![Test Results Part 2](screenshots/runner-results-2.png)