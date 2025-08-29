# BFHL REST API – FastAPI Implementation

This project is a submission for the **Bajaj Finserv Health Limited (BFHL) API challenge**.  
It implements a REST API with the specified requirements using **Python + FastAPI**, and can be deployed on platforms like **Render**, **Railway**, or **Heroku**.

---

## 📌 Objective

Build and host a REST API (Method: `POST`) that accepts an array of values and returns:

1. Status (`is_success`)
2. User ID (format: `{full_name_ddmmyyyy}`)
3. Email ID
4. College Roll Number
5. Array of **even numbers**
6. Array of **odd numbers**
7. Array of **alphabets** (converted to uppercase)
8. Array of **special characters**
9. **Sum** of all numeric values
10. **Concatenation string**: All alphabets reversed, alternating caps

---

## 🛠️ Tech Stack

- **Language**: Python 3.12+
- **Framework**: FastAPI
- **Server**: Uvicorn (ASGI)
- **Deployment Options**: Render / Railway / Heroku
- **Package Manager**: pip

---

## 📂 Project Structure


Bajaj_Finserv/
│
├── main.py # Main FastAPI application
├── test.py # Local test script using requests
├── requirements.txt # Project dependencies
├── Procfile # Process declaration (for deployment)
└── README.md # Documentation