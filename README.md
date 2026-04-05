# 💰 Personal Finance Management Backend API

## 📌 Project Description

This project is a backend system for managing personal finance data.
It allows users to register, login, and manage financial records such as income and expenses.
The system includes role-based access control and provides summary analytics for dashboard usage.

---

## 🚀 Features

* User Registration & Login (JWT Authentication)
* Role-Based Access Control (Admin, Analyst, Viewer)
* Add, Update, Delete Financial Records
* View Records with Filtering (type, category, date)
* Financial Summary (income, expense, balance)
* Category-wise Summary
* Input Validation & Error Handling

---

## 🧑‍💻 Roles & Permissions

| Role    | Permissions                                |
| ------- | ------------------------------------------ |
| Admin   | Full access (Create, Read, Update, Delete) |
| Analyst | Add, View, and Summary access              |
| Viewer  | View only                                  |

---

## 🛠️ Tech Stack

* Python
* Flask
* SQLAlchemy
* SQLite
* JWT Authentication

---

## 📂 Project Structure

```
Finance-Backend/
│
├── app.py
├── models.py
├── database.py
├── routes/
│   ├── auth_routes.py
│   └── record_routes.py
├── instance/
│   └── finance.db
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

1. Clone the repository

   ```
   git clone <your-repo-link>
   cd Finance-Backend
   ```

2. Create virtual environment

   ```
   python -m venv venv
   ```

3. Activate environment

   ```
   venv\Scripts\activate   (Windows)
   ```

4. Install dependencies

   ```
   pip install -r requirements.txt
   ```

5. Run the server

   ```
   python app.py
   ```

Server will run at:
👉 http://127.0.0.1:5000

---

## 📡 API Overview

| Method | Endpoint            | Description        |
| ------ | ------------------- | ------------------ |
| POST   | /register           | Register user      |
| POST   | /login              | Login user         |
| GET    | /records            | Get all records    |
| POST   | /add_record         | Add record         |
| PUT    | /update_record/<id> | Update record      |
| DELETE | /delete_record/<id> | Delete record      |
| GET    | /summary            | Financial summary  |
| GET    | /category_summary   | Category breakdown |

---

## 🔎 Filtering Examples

```
GET /records?type=income
GET /records?category=food
GET /records?date=2026-04-01
```

---

## 📌 Sample Request & Response

### ➤ Add Record

**Request:**

```
POST /add_record
Content-Type: application/json
Authorization: Bearer <token>

{
  "amount": 5000,
  "type": "income",
  "category": "salary",
  "date": "2026-04-01",
  "notes": "monthly salary"
}
```

**Response:**

```
{
  "message": "Record added successfully"
}
```

---
## 📬 Postman Collection

A Postman collection is included in this repository to make API testing easier.

### 📂 Location
/postman/finance-api.postman_collection.json

### 🌐 Live API Documentation
https://documenter.getpostman.com/view/53682139/2sBXiqE951###

### 🚀 How to Use
1. Open Postman
2. Click on "Import"
3. Select the JSON file from the `/postman` folder
4. Run the APIs directly

This collection contains all endpoints including authentication, records, and summary APIs.

---

## 🧪 Testing

APIs were tested using Postman.

---

## 📌 Assumptions

* JWT token is required for all protected routes
* Each user can access only their own records
* SQLite is used for simplicity

---

## 🔐 Security Note

* Password hashing is recommended for production use.
* JWT is used for authentication and route protection.

---

## 📈 Future Improvements

* Pagination
* Deployment (Render/Heroku)
* Frontend integration
* Advanced analytics (monthly trends, charts)

---

## 👩‍💻 Author

**Nikhitha**

---