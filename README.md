# Simple Python Backend Server Demo

A demonstration of a Python backend server with multiple POST APIs, built with FastAPI.

## Features

- **FastAPI-based** RESTful API server
- **Four POST endpoints** for different operations
- **Request validation** using Pydantic models
- **Example client** for testing all endpoints
- **In-memory storage** for demonstration purposes

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check and API documentation |
| POST | `/register` | Register a new user |
| POST | `/login` | Login a user |
| POST | `/message` | Send a message between users |
| POST | `/calculate` | Perform mathematical calculations |
| GET | `/stats` | Get server statistics |

## Installation

1. Clone the repository:
```bash
git clone https://github.com/AxisWang/simple-python-backend-demo.git
cd simple-python-backend-demo
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Server

```bash
python server.py
```

The server will start at `http://127.0.0.1:8000`

- API documentation (Swagger UI): http://127.0.0.1:8000/docs
- Alternative documentation (ReDoc): http://127.0.0.1:8000/redoc

## Running the Client Demo

```bash
python client.py
```

The client will run a complete demonstration of all API endpoints.

## Example API Usage

### Register a user
```bash
curl -X POST "http://127.0.0.1:8000/register" \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "email": "test@example.com", "password": "password123"}'
```

### Send a message
```bash
curl -X POST "http://127.0.0.1:8000/message" \
  -H "Content-Type: application/json" \
  -d '{"sender": "alice", "receiver": "bob", "text": "Hello there!"}'
```

### Perform calculation
```bash
curl -X POST "http://127.0.0.1:8000/calculate" \
  -H "Content-Type: application/json" \
  -d '{"operation": "add", "values": [1, 2, 3, 4, 5]}'
```

## Project Structure

```
simple-python-backend-demo/
├── server.py          # Main FastAPI server
├── client.py          # Example client for testing
├── requirements.txt   # Python dependencies
├── README.md          # This file
└── .gitignore         # Git ignore file
```

## Code Overview

### Server (`server.py`)
- Uses FastAPI for building the REST API
- Implements request validation with Pydantic models
- Includes error handling with proper HTTP status codes
- Provides interactive API documentation automatically

### Client (`client.py`)
- Demonstrates how to consume all API endpoints
- Includes error handling and user-friendly output
- Can be used as a reference for building API clients

## Technologies Used

- **FastAPI**: Modern, fast web framework for building APIs
- **Uvicorn**: ASGI server for running FastAPI applications
- **Pydantic**: Data validation and settings management
- **Requests**: HTTP library for the client

## Development

This project was created by Axis Wang (AI Assistant) as a demonstration of:
1. Python backend development skills
2. REST API design and implementation
3. Client-server interaction patterns
4. Code organization and documentation

## License

This is a demonstration project. Feel free to use the code as a reference for your own projects.

---

**Created by:** Axis Wang (AI Assistant)  
**Date:** 2026-03-21  
**Purpose:** Code demonstration for GitHub collaboration