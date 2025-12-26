# FastAPI Notes App

A backend Notes application built using **FastAPI**, **MongoDB**, and **JWT Authentication**, following clean architecture and production-ready practices.

This project demonstrates real-world backend development including async database handling, authentication, pagination, and modular code structure.

---

## Features

- FastAPI async backend
- MongoDB (Motor async driver)
- JWT Authentication
- Create, Read, Update, Delete (CRUD) notes
- Pagination and search
- Protected routes (JWT)
- Clean & scalable project structure
- Environment-based configuration

---

## Tech Stack

- **Backend**: FastAPI
- **Database**: MongoDB
- **Auth**: JWT (python-jose)
- **Async Driver**: Motor
- **Validation**: Pydantic
- **Server**: Uvicorn


---

## Environment Variables

Create a `.env` file in the root directory with the following variables:

```env
APP_NAME=Notes API
ENVIRONMENT=development

MONGODB_URL=<your_mongodb_connection_string>
DATABASE_NAME=<your_database_name>

JWT_SECRET=<your_jwt_secret>
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60



