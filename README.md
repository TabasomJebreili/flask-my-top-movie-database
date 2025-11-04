# 🎬 Flask Movie Database App

![App Demo](Animation.gif)

A Flask web application that integrates with **The Movie Database (TMDB)** API and stores movie details in a local
**SQLite database**.You can search for movies, add them to your personal collection, edit their ratings and reviews,
or delete them from your list — all through a clean Bootstrap 5 interface.

---

## 🚀 Features
- 🔎 Search movies from TMDB API  
- 🗂️ Store movie data locally in SQLite  
- ✏️ Edit ratings and reviews  
- 🗑️ Delete movies from your list  
- 💅 Styled with Flask-Bootstrap  
- 🔐 Environment variables for security (`.env`)

---

## 🧰 Tech Stack
- **Python 3.x**  
- **Flask**  
- **Flask-Bootstrap 5**  
- **Flask-WTF**  
- **SQLAlchemy**  
- **TMDB API**  
- **SQLite**

---

## ⚙️ Installation

git clone https://github.com/TabasomJebreili/flask-my-top-movie-database.git
cd flask-movie-database-app
python -m venv .venv
source venv/bin/activate  # On Windows: .\venv\Scripts\activate
pip install -r requirements.txt

## 🔑 Environment Variables
Create a .env file in the project root and add the following:
API_KEY=your_tmdb_api_key
api_url=https://api.themoviedb.org/3/search/movie
SECRET_KEY=your_flask_secret

## 🧠 About
This project was built for learning Flask, databases, and API integration.
It demonstrates CRUD operations (Create, Read, Update, Delete) using SQLAlchemy ORM with a user-friendly web interface.
