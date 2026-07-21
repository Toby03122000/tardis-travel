# 🚀 TARDIS Travel

A full-stack accommodation booking platform inspired by Airbnb, allowing users to list and book properties across space and time.

Developed in five days as part of the Makers Academy Software Engineering Bootcamp by **Ian Blanshard**, **Clare Harding**, **Amy Holland** and myslef (**Toby Edwards Rean**) following Agile development practices.

---

## 🛠️ Technologies

- Python
- Flask
- PostgreSQL
- HTML
- CSS
- Pytest
- Playwright

---

## ✨ Features

- User registration
- Create and manage property listings
- Browse available accommodation across space and time
- Submit booking requests for listed properties
- Approve or reject booking requests
- Database-backed full-stack application
- Comprehensive automated testing

---

## 👨🏼‍💻 My Contributions

My primary responsibilities included:

- Designed and implemented the **Places** model and property listing functionality.
- Developed the booking request approval and rejection workflow.
- Integrated the frontend, backend and database to deliver end-to-end functionality.
- Iterated on multiple backend solutions to implement booking approval without relying on JavaScript.
- Maintained comprehensive automated test coverage throughout development.

---

## 📚 What I Learned

This project strengthened my experience with:

- Agile software development within a collaborative team.
- Building full-stack web applications using Flask and PostgreSQL.
- Designing relational database models and application architecture.
- Test-driven development (TDD) using Pytest.
- Collaborating with Git and GitHub using feature branches, pull requests and code reviews.

---

## 📸 Screenshots

<p align="center">
    <img src="images/listings-page.png" width="100%" alt="Listings Page" />
    <img src="images/bookings-page.png" width="48%" alt="Bookings Page" />
    <img src="images/manage-bookings-page.png" width="48%" alt="Manage Bookings Page" />
</p>

---

## ⚙️ Local Setup

> **Note:** If you encounter a `ModuleNotFoundError`, deactivate and reactivate your virtual environment.

### 1. Create and activate a virtual environment

```bash
python -m venv makersbnb-venv
source makersbnb-venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
playwright install
```

### 3. Create the databases

```bash
createdb YOUR_PROJECT_NAME
createdb YOUR_PROJECT_NAME_TEST
```

### 4. Configure the database connection

Open:

```text
lib/database_connection.py
```

Update the development and test database names to match the databases you created.

### 5. Seed the database

```bash
psql -h 127.0.0.1 YOUR_PROJECT_NAME < seeds/database_schema.sql
```

### 6. Run the test suite

```bash
pytest -sv
```

### 7. Start the application

```bash
python app.py
```

Visit:

```text
http://localhost:5001
```

---

## 👥 Team

This project was developed by:

- Ian Blanshard
- Clare Harding
- Amy Holland
- Toby Edwards Rean

as part of the **Makers Academy Software Engineering Bootcamp**.