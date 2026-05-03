# Blog API

A full-stack blog platform built with FastAPI and PostgreSQL.
The goal of this project was to understand how a REST API works end-to-end — from database models to JWT authentication to a working frontend UI.

---

## Purpose

This project was built to learn and practice:

- How FastAPI handles HTTP requests (GET, POST, PUT, DELETE)
- How JWT authentication protects endpoints
- How SQLAlchemy models map to database tables
- How Pydantic validates incoming request data
- How a real frontend communicates with a backend API
- How to run PostgreSQL locally using Docker

---

## Features

- User registration and login with JWT tokens
- Password hashing with bcrypt
- Create, edit, and delete blog posts (only your own)
- Comment on any post (login required)
- Filter posts by category
- Full frontend UI — no framework, plain HTML/CSS/JS

---

## Screenshots

| Login | Register |
|-------|----------|
| ![Login](ui/screenshots/blog_login.png) | ![Register](ui/screenshots/blog_register.png) |

| Home | Post Detail |
|------|-------------|
| ![Home](ui/screenshots/Blog_ui1.png) | ![Post](ui/screenshots/blog_ui2.png) |

---

## Tech Stack

```
FastAPI       → REST API framework, auto-generates /docs
SQLAlchemy    → ORM — Python models map to PostgreSQL tables
Pydantic      → Request/response validation and serialization
JWT (PyJWT)   → Token-based authentication
bcrypt        → Password hashing
PostgreSQL    → Database (runs in Docker locally)
Docker        → Runs PostgreSQL without local installation
HTML/CSS/JS   → Frontend UI (no framework)
```

---

## Project Structure

```
blog-api/
├── app/
│   ├── main.py         # FastAPI app, CORS, router registration
│   ├── database.py     # PostgreSQL connection + session
│   ├── models.py       # SQLAlchemy models (User, Post, Comment)
│   ├── schemas.py      # Pydantic schemas (request/response shapes)
│   ├── auth.py         # JWT create/decode, bcrypt, get_current_user
│   └── routers/
│       ├── auth.py     # POST /auth/register, POST /auth/login
│       ├── posts.py    # GET/POST/PUT/DELETE /posts
│       └── comments.py # GET/POST /posts/{id}/comments
└── ui/
    └── index.html      # Frontend — login, register, post list, post detail
```

---

## Setup

### 1. Start PostgreSQL with Docker

```bash
docker run -d \
  --name blog_postgres \
  -e POSTGRES_USER=emel \
  -e POSTGRES_PASSWORD=1234 \
  -e POSTGRES_DB=blog_db \
  -p 5432:5432 \
  postgres
```

> No PostgreSQL installation needed — Docker handles everything.

### 2. Install dependencies

```bash
pip3 install fastapi uvicorn sqlalchemy psycopg2-binary pyjwt passlib[bcrypt] bcrypt==4.0.1 --break-system-packages
```

### 3. Start the API

```bash
uvicorn app.main:app --reload
```

### 4. Open the UI

```bash
cd ui
python3 -m http.server 3000
```

Then open: `http://localhost:3000`

API docs available at: `http://localhost:8000/docs`

---

## API Endpoints

### Auth
```
POST /auth/register   → Create account
POST /auth/login      → Login, get JWT token
```

### Posts
```
GET    /posts/         → List all posts (filter by ?category=)
GET    /posts/{id}     → Get single post with comments
POST   /posts/         → Create post (JWT required)
PUT    /posts/{id}     → Update post (JWT + author only)
DELETE /posts/{id}     → Delete post (JWT + author only)
```

### Comments
```
GET  /posts/{id}/comments   → List comments
POST /posts/{id}/comments   → Add comment (JWT required)
```

---

## How JWT Works Here

```
1. User registers → password is hashed with bcrypt → saved to DB
2. User logs in   → password verified → JWT token returned
3. User makes request with token in header:
   Authorization: Bearer <token>
4. FastAPI decodes token → finds user → allows or rejects request
5. Only the post author can edit or delete their own posts
```

---

## Roles & Permissions

| Action | Who can do it |
|--------|--------------|
| Read posts | Everyone |
| Read comments | Everyone |
| Create post | Logged in users |
| Edit/delete post | Post author only |
| Add comment | Logged in users |
