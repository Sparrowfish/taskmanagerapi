# Task Manager API

A task management API built with **Django** and **Django REST Framework (DRF)**.  
This project is designed as a backend service to manage users, projects, and tasks, and it can be integrated with any frontend (e.g., React).

---

## Project Description
The project includes three main apps:  

- **Users** : Handles user registration, authentication, and profiles.  
- **Projects** : Allows users to create and manage projects.  
- **Tasks** : Provides task creation, assignment, and status tracking within projects.  

The API is designed to be consumed by a frontend or any client that supports RESTful communication.

---

## Features
- User authentication (register, login, logout)  
- Create and manage projects  
- Add, assign, and track tasks  
- RESTful API endpoints for integration  

---

## Tech Stack
- Python 3  
- Django  
- Django REST Framework  
- Python Decouple (for environment variables)  
- SQLite (default, can be swapped with PostgreSQL)  
- Django CORS headers (for frontend integration)  

---

## Project Structure
taskmanagerapi/
│── manage.py
│── requirements.txt
│── .env
│── .gitignore
│── users/ # User registration, login, JWT auth
│── projects/ # Projects model, CRUD
│── tasks/ # Tasks model, CRUD, linked to projects
│── taskmanagerapi/
└── settings.py


---

## Installation & Setup

1. **Clone the repo**
   ```bash
   git clone https://github.com/Sparrowfish/taskmanagerapi.git
   cd taskmanagerapi
2. **Create virtual environment**
    python -m venv venv
    ```
    Activate:
    venv\Scripts\activate   # Windows
    source venv/bin/activate # Mac/Linux
4. **Install dependencies**
    pip install -r requirements.txt
5. **Set up environment variables**
    cp .env.txt .env
   ```
    Edit .env with your own values
7. **Run the server**
    python manage.py runserver

---

## API Endpoints

### Users
- POST /api/users/register/
- POST /api/users/login/
- GET /api/users/profile/

### Projects
- GET /api/projects/
- POST /api/projects/
- GET /api/projects/<int:pk>/
- PUT /api/projects/<int:pk>/
- DELETE /api/projects/<int:pk>/

### Tasks
- GET /api/tasks/
- POST /api/tasks/
- GET /api/tasks/<int:pk>/
- PUT /api/tasks/<int:pk>/
- DELETE /api/tasks/<int:pk>/

---

## Testing
To run tests, use the following command:
python manage.py test

---

## Future Improvements
- Add project collaborators

- Task deadlines and status tracking

- Email notifications
