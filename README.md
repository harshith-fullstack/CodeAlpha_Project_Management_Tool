# 🚀 TASKFLOW – Collaborative Project Management Tool

**Plan Smarter. Collaborate Better. Get Things Done.**

TASKFLOW is a full-stack collaborative project management web application inspired by Trello and Asana. It helps teams organize projects, assign tasks, track progress, and communicate efficiently through a centralized workspace.

## ✨ Features

- 🔐 **User Authentication** – Secure registration, login, and logout.
- 📊 **Dashboard** – View project statistics and task progress.
- 📁 **Project Management** – Create and manage collaborative projects.
- 📋 **Kanban Board** – Organize tasks into To Do, In Progress, and Done.
- 👥 **Team Collaboration** – Add team members to projects.
- 📝 **Task Management** – Create tasks, assign members, set priorities, and deadlines.
- 💬 **Task Comments** – Communicate and share updates within tasks.
- 🔔 **Notifications** – Receive alerts for assignments and project activity.
- 📱 **Responsive Design** – Modern interface for desktop and mobile devices.

## 🛠️ Technologies Used

| Technology   | Purpose                   |
| ------------ | ------------------------- |
| Python       | Backend programming       |
| Django       | Backend framework         |
| SQLite       | Database                  |
| HTML5        | Frontend structure        |
| CSS3         | Styling and responsive UI |
| JavaScript   | Frontend interactions     |
| Git & GitHub | Version control           |

## 🎨 UI Design

TASKFLOW uses a modern **Midnight Navy + Electric Violet + Cyan** theme to provide a clean and professional SaaS dashboard experience.

## 📂 Project Structure

```text
TASKFLOW/
│
├── taskflow/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── workspace/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── admin.py
│
├── templates/
│   ├── base.html
│   └── workspace/
│
├── static/
│   ├── css/
│   └── js/
│
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/TASKFLOW-Project-Management.git
```

### 2. Navigate to the project

```bash
cd TASKFLOW-Project-Management
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Create database migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Run the development server

```bash
python manage.py runserver
```

### 8. Open the application

Visit:

```text
http://127.0.0.1:8000/
```

## 🔑 Admin Panel

Create an administrator account:

```bash
python manage.py createsuperuser
```

Access the Django admin panel:

```text
http://127.0.0.1:8000/admin/
```

## 🔮 Future Enhancements

- Drag-and-drop task management.
- Real-time updates using WebSockets.
- Live team chat.
- Advanced project analytics.
- File attachments.
- Docker deployment.
- Cloud database integration.

## 🎯 Project Objective

The main objective of TASKFLOW is to simplify team collaboration and project organization by providing an integrated platform for task assignment, progress tracking, and communication.

## 👨‍💻 Developer

**Kamidi Harshith Reddy**

Python Full Stack Developer | Software Engineering Enthusiast

GitHub: [https://github.com/harshith-fullstack](https://github.com/harshith-fullstack)

---

⭐ If you find this project interesting, consider giving it a star!

**Built with Python, Django, and creativity.**
