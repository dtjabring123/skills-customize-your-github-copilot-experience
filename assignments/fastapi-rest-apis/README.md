# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Learn how to build a REST API using the FastAPI framework by creating endpoints, validating request data, and returning clear HTTP responses.
By the end of this assignment, you will have a small API that supports creating, reading, updating, and deleting resources.

## 📝 Tasks

### 🛠️ Set Up a FastAPI Application

#### Description
Create a FastAPI app instance and run it locally so you can test endpoints in your browser or with an API client.
Define an in-memory data store to keep track of items.

#### Requirements
Completed program should:

- Create a FastAPI app object named `app`
- Include an in-memory list or dictionary to store item data
- Run successfully with `uvicorn` on a local development server


### 🛠️ Implement Core CRUD Endpoints

#### Description
Add endpoints to create, read, update, and delete items in your in-memory store.
Use path parameters to target specific items.

#### Requirements
Completed program should:

- Implement `POST /items` to create a new item
- Implement `GET /items` and `GET /items/{item_id}` to read items
- Implement `PUT /items/{item_id}` and `DELETE /items/{item_id}` to update and remove items


### 🛠️ Validate Data and Return Proper Responses

#### Description
Use Pydantic models to validate incoming request bodies and ensure your API returns meaningful status codes and error messages.
Handle missing items gracefully.

#### Requirements
Completed program should:

- Define request/response models with Pydantic
- Return `404` when an item does not exist
- Return clear success and error messages with appropriate HTTP status codes
