# 🎓 Thesis Management System

A console-based Thesis Management System developed in Python.
This project simulates the workflow of thesis management in a university, including thesis requests, defense requests, grading, and thesis archive management.

## ✨ Features

### 👨‍🎓 Student
- Request a thesis
- View thesis request status
- Resubmit rejected thesis requests
- Submit defense request
- Search in the thesis bank

### 👨‍🏫 Professor
- Review thesis requests
- Approve or reject defense requests
- Schedule defense sessions
- Register guide and reviewer grades
- Search in the thesis bank

### 📚 Thesis Bank
- Store completed theses
- Search by:
  - Title
  - Keywords
  - Author
  - Professor
  - Year
  - Internal Reviewer

### ⚙️ System
- Thesis capacity management
- Guide professor capacity management
- Internal reviewer capacity management
- Automatic final grade calculation
- Automatic defense result evaluation
- Automatic transfer to thesis bank after successful defense

---

## 🛠️ Technologies

- Python 3
- JSON (Data Storage)
- Modular Programming

---

## 📁 Project Structure

```
PY-Thesis-Management-System
│
├── data/
│   ├── user.json
│   ├── theses.json
│   ├── thesis_requests.json
│   ├── defense_requests.json
│   └── thesis_bank.json
│
├── services/
│   ├── thesis_service.py
│   └── defense_service.py
│
├── utils/
│   └── file_handler.py
│
├── config.py
├── main.py
└── README.md
```

---

## 🚀 How to Run

1. Clone the repository

```bash
git clone <repository-url>
```

2. Open the project folder

3. Run

```bash
python main.py
```

---

## 📌 Project Workflow

Student

→ Thesis Request

→ Professor Approval

→ Defense Request

→ Defense Scheduling

→ Grade Registration

→ Final Grade Calculation

→ Thesis Added to Thesis Bank

---

## 👨‍💻 Author

Developed by **Yousef**