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

## Request 4. Create a post (POST)

| Field | Value |
| --- | --- |
| URL | https://jsonplaceholder.typicode.com/posts |
| Method | POST |
| Body | title, body, userId |
| Status | 201 Created |

**Observation:** the server returned the sent data and a new id (101). The post is not really saved: GET /posts/101 returns 404. This API only simulates changes.

## Request 5. Update a post (PUT vs PATCH)

| Method | Body | Result |
| --- | --- | --- |
| PUT /posts/1 | all fields | 200 OK, the whole post is replaced |
| PATCH /posts/1 | only title | 200 OK, other fields stay unchanged |

## Request 6. Delete a post (DELETE)

| Field | Value |
| --- | --- |
| URL | https://jsonplaceholder.typicode.com/posts/1 |
| Method | DELETE |
| Status | 200 OK |

**Observation:** the response body is an empty object `{}`.