# Flask User Management REST API

This project is a simple **Flask-based REST API** that manages user data using **in-memory storage**. It demonstrates the fundamentals of API development, including CRUD operations, HTTP methods, routes, and JSON handling.

---

## 🚀 Features

* Create a new user (POST)
* Get all users (GET)
* Update a user (PUT)
* Delete a user (DELETE)
* In-memory dictionary used as temporary database
* Clean and simple Flask structure

---

## 🛠 Tech Stack

* **Python 3**
* **Flask**
* **Postman / cURL** (for testing)

---

## 📁 Project Structure

```
project/
│   app.py
│   README.md
```

---

## ▶️ How to Run the Project

### 1. Install dependencies

```
pip install flask
```

### 2. Run the server

```
python app.py
```

### 3. Server will start at:

```
http://127.0.0.1:5000
```

---

## 📌 API Routes

### ✔ Get all users

**GET** `/users`

### ✔ Create a user

**POST** `/users`

```json
{
  "id": "1",
  "name": "Thiyagarajan"
}
```

### ✔ Update a user

**PUT** `/users/1`

```json
{
  "name": "Thiyagu"
}
```

### ✔ Delete a user

**DELETE** `/users/1`

---

## 🧪 Testing With cURL

### Create a user

```
curl -X POST http://127.0.0.1:5000/users -H "Content-Type: application/json" -d "{\"id\":\"1\", \"name\":\"Thiyagu\"}"
```

### Get users

```
curl http://127.0.0.1:5000/users
```

---

## 💬 Interview Questions Covered

* What is Flask?
* What is REST?
* Difference between GET & POST?
* How does a route work?
* What is request.json?
* Status codes (200, 404, 201...)
* How to run a Flask app?
* What is JSON?
* How to test API?
* Can we use a database instead of memory?

---

## 📌 Submission Reminder

Add this project to a **GitHub repo** and submit using the provided link.

---

If you want, I can generate:

* A **Postman collection JSON**
* A **folder template**
* A **requirements.txt** file
* A more advanced version with **database (SQLite / Postgres)**
