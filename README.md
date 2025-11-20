# ✅ Todo List App


![Todo List Screenshot 1](screenshot/image-1.png)  
![Todo List Screenshot 2](screenshot/image-2.png)
![Todo List Screenshot 3](screenshot/image-3.png)



The **Todo List App** is a simple and functional task management application built with **Python (v3.12)** and **PySide6 (Qt for Python)**.

You can add, edit, delete, and mark tasks as done.
All tasks are stored in an **SQLite database**, so data persists even after closing the app.

---

## ✨ Features

- ➕ Add new tasks easily
- 
- 📝 Edit tasks by pressing Enter after clicking the edit button
- 
- ❌ Delete tasks with a confirmation dialog
- 
- ✔️ Mark tasks as completed (with automatic strike-through)
- 
- 💾 SQLite-powered persistent storage
- 
- 🪟 Clean and simple PySide6 UI
- 
- ⚡ Auto-refresh task list after every change

---

## 🎯 How It Works

The app uses a grid layout to dynamically load all tasks from the database.
Each task row contains:

- Component	Description
- ✔️ CheckBox	Shows task title & marks it as done
- ✏️ Edit Button	Enables edit mode using QLineEdit
- ❌ Delete Button	Removes task from database
- 📝 QLineEdit	Appears when editing a task

---

All logic is handled in the Main class, and database operations are in the Database class.

## 🗂️ Project Structure
project-folder/
│── main.py
│── database.py
│── todolist_DB.db
│── ui_mainwindow.py
│── screenshot/
│     ├── image-1.png
│     ├── image-2.png
│     └── image-3.png
│── README.md

---

## 🛠️ How to Run

Install dependencies:

pip install PySide6


Run the application:

python main.py

---

## 📦 Database

The SQLite database stores all tasks in a table named task with fields:

Field	    Type	    Description
id	        INTEGER	    Primary key
title	    TEXT	    Task title
is_done	    INTEGER	    0 = not done, 1 = completed

All CRUD operations are implemented manually using SQL queries.

---

## 🚀 Future Improvements

- 🌙 Dark / Light mode switch
- 
- 📅 Add due dates
- 
- 🔍 Search and filter tasks
- 
- 🔔 Notifications for deadlines
- 
- 🎨 Custom themes

---

## 👨‍💻 Author

Created with ❤️ by Sajjad Saljoghi