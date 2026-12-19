# HTTP and API observations

Notes made with Chrome DevTools (Network tab).

## Request 1. Login form

| Field | Value |
| --- | --- |
| URL | https://automationexercise.com/login |
| Method | POST |
| Status | 200 OK |
| Payload | email, password, csrfmiddlewaretoken |

**Observation:** the server returns 200 OK even for wrong credentials and shows the error text on the page. A REST API would normally return 401 here.

## Request 2. Existing user (JSONPlaceholder)

| Field | Value |
| --- | --- |
| URL | https://jsonplaceholder.typicode.com/users/1 |
| Method | GET |
| Status | 200 OK |

**Observation:** the response is a JSON object with fields id (number), name (string), and nested objects address and company.

## Request 3. Non-existing user (JSONPlaceholder)

| Field | Value |
| --- | --- |
| URL | https://jsonplaceholder.typicode.com/users/99999 |
| Method | GET |
| Status | 404 Not Found |

**Observation:** the server correctly returns 404 for a resource that does not exist.