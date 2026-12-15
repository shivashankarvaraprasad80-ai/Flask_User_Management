# User Management REST API using Flask

## Project Overview

The **User Management REST API** is a Python-based web application developed using the Flask framework. It provides RESTful endpoints to perform CRUD (Create, Read, Update, Delete) operations on user information.

The API allows clients to create new users, retrieve user details, update existing records, and delete users through HTTP requests. User information is stored temporarily using a Python dictionary.

## Objectives

- Understand REST API development using Flask.
- Implement HTTP methods such as GET, POST, PUT, and DELETE.
- Handle JSON request and response data.
- Understand HTTP status codes.
- Test API endpoints using Postman.

## Technologies Used

- **Programming Language:** Python
- **Framework:** Flask
- **API Testing Tool:** Postman
- **Data Storage:** Python Dictionary (In-Memory Storage)
- **Data Format:** JSON
- **Version Control:** Git and GitHub

## Project Structure

```text
Flask-User-Management-API/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Features

1. Retrieve all registered users.
2. Retrieve an individual user using their ID.
3. Create a new user with name and email.
4. Update existing user information.
5. Delete a user using their ID.
6. Return appropriate JSON responses and HTTP status codes.
7. Validate incoming JSON request data.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd Flask-User-Management-API
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / Ubuntu:**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Flask Application

```bash
python app.py
```

The application will run at:

`http://127.0.0.1:5000`

## API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| GET | `/users` | Retrieve all users |
| GET | `/users/<id>` | Retrieve a user by ID |
| POST | `/users` | Create a new user |
| PUT | `/users/<id>` | Update user information |
| DELETE | `/users/<id>` | Delete a user |

## API Usage and Examples

### 1. GET – Retrieve All Users

**Endpoint:**

```http
GET /users
```

Retrieves all available user records.

### 2. GET – Retrieve User by ID

**Endpoint:**

```http
GET /users/1
```

Retrieves information about a specific user.

### 3. POST – Create a New User

**Endpoint:**

```http
POST /users
```

**Request Body:**

```json
{
    "name": "Arjun",
    "email": "arjun@example.com"
}
```

Creates a new user and assigns a unique ID.

### 4. PUT – Update Existing User

**Endpoint:**

```http
PUT /users/1
```

**Request Body:**

```json
{
    "name": "Shiva Kumar",
    "email": "shivakumar@example.com"
}
```

Updates the name and email of the specified user.

### 5. DELETE – Delete a User

**Endpoint:**

```http
DELETE /users/2
```

Deletes the specified user from the in-memory storage.

## HTTP Status Codes

| Status Code | Meaning |
|---|---|
| 200 | OK – Request successful |
| 201 | Created – User created successfully |
| 400 | Bad Request – Invalid request data |
| 404 | Not Found – User does not exist |

## Testing

The API endpoints are tested using **Postman**.

The testing process includes:

- Sending GET requests to retrieve user information.
- Sending POST requests with JSON data to create users.
- Sending PUT requests to update existing users.
- Sending DELETE requests to remove users.
- Verifying API responses and HTTP status codes.

## Data Storage

This project uses a Python dictionary as an in-memory data store.

**Note:** User information is temporary and will be lost whenever the Flask application restarts. A persistent database can be integrated in future versions.

## Learning Outcomes

Through this project, I gained practical experience in:

- Developing REST APIs using Python and Flask.
- Understanding HTTP methods and request handling.
- Working with JSON data.
- Implementing CRUD operations.
- Handling HTTP status codes and validation.
- Testing APIs using Postman.

## Author

**Shiva Shankar**

Python Developer Internship – Task 4

## License

This project is developed for educational and internship purposes.
