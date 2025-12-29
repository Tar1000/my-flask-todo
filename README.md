# Flask To-Do List App

A simple, beginner-friendly Task Management application built with **Python Flask** and **SQLite**. This app allows you to Create, Read, Update, and Delete (CRUD) tasks, with data persistence handled by a local database.

## Features
- **Add Tasks:** Quickly add new items to your list.
- **Mark as Done:** Toggle tasks between "Done" and "To Do".
- **Delete Tasks:** Remove items permanently.
- **Data Persistence:** Tasks are saved in a local SQLite database (`todo.db`), so they survive page refreshes and server restarts.

---

## Prerequisites
- Python 3.x installed on your machine.

---

## Installation & Setup

Follow these steps to get the app running on your computer.

### 1. Project Setup
Download or clone the project files into a folder (e.g., `todo_app`). Open your terminal/command prompt and navigate to that folder:

```bash
cd todo_app

---

## 🚀 Deployment (Host on Render)

You can host this app for free on [Render](https://render.com).

### Prerequisites
1. You must have a **GitHub account**.
2. Push this project code to a new **GitHub Repository**.

### Steps to Deploy
1. **Create a Render Account:**
   Go to [dashboard.render.com](https://dashboard.render.com) and sign up/login with GitHub.

2. **Create New Web Service:**
   - Click the **"New +"** button.
   - Select **"Web Service"**.
   - Choose **"Build and deploy from a Git repository"**.
   - Select the repository you just created.

3. **Configure Settings:**
   Render will detect the language, but ensure these settings are correct:
   - **Name:** (Give your app a name, e.g., `my-flask-todo`)
   - **Region:** (Choose the one closest to you)
   - **Branch:** `main` (or `master`)
   - **Runtime:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`

4. **Deploy:**
   - Click **"Create Web Service"**.
   - Render will start building your app. Watch the logs!
   - Once it says "Live", click the URL at the top (e.g., `https://my-flask-todo.onrender.com`).

### ⚠️ Important Note on Database
Since this app uses **SQLite** (a file-based database) and Render's free tier uses an **ephemeral file system**:
- **Your data will reset** every time the app restarts or you deploy new code.
- This is fine for testing/learning! For a real production app, you would switch from SQLite to a dedicated database like PostgreSQL.