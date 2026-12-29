# ConnectHub 🌐
### Connect. Share. Grow Together.

**ConnectHub** is a Django-powered social networking platform designed to bring people together through meaningful interactions, content sharing, and online communication.

The platform provides users with a space to create posts, discover people, build connections, and communicate through a clean, responsive interface.

[View Repository](https://github.com/betelhempawlos4-eng/connect-hub)

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔐 Authentication | User registration, login, and logout |
| 📰 Social Feed | Explore posts from users and followed accounts |
| ✍️ Post Management | Create, edit, and delete posts |
| 🖼️ Image Uploads | Share images with posts |
| ❤️ Likes & Comments | Interact with community posts |
| 🤝 Following | Follow and unfollow other users |
| 👤 User Profiles | Personal information, bios, and profile images |
| 🔎 Discover | Search for and explore other users |
| 💬 Messaging | Private conversations between users |
| 🔔 Notifications | Stay informed about community interactions |
| 🔖 Bookmarks | Save posts for later |
| 📱 Responsive UI | Layout designed for desktop and mobile screens |

## 🛠️ Technology Stack

**Backend**
- Python
- Django

**Frontend**
- HTML5
- CSS3
- JavaScript
- Font Awesome
- Google Fonts

**Database & Media**
- SQLite
- Pillow

## 📁 Project Structure

```text
connect-hub/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── core/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── templates/
│   └── core/
│
├── static/
│   ├── css/
│   └── js/
│
├── media/
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Getting Started

Follow these steps to run ConnectHub locally.

### Prerequisites

- Python installed
- Git installed
- pip package manager

### 1. Clone the repository

```bash
git clone https://github.com/betelhempawlos4-eng/connect-hub.git
cd connect-hub
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create an administrator account

```bash
python manage.py createsuperuser
```

### 7. Start the development server

```bash
python manage.py runserver
```

Open your browser and visit:

**http://127.0.0.1:8000/**

## ⚙️ Administration

ConnectHub includes Django's administration interface.

Access it at:

**http://127.0.0.1:8000/admin/**

Sign in using the administrator account created during setup.

## 🧪 Development Checks

Check the Django project configuration:

```bash
python manage.py check
```

Check for uncreated migrations:

```bash
python manage.py makemigrations --check
```

Run automated tests:

```bash
python manage.py test
```

**Testing note:** The initial project currently has no automated test cases. The test suite should be expanded as the application develops.

## 🔒 Security Notes

- Do not commit passwords, secret keys, or private environment variables.
- Keep the local SQLite database out of public repositories.
- Use environment-based configuration and disable Django debug mode before production deployment.
- Uploaded media should be stored using an appropriate production storage service when deployed.

## 🎯 Project Goals

ConnectHub was developed as a full-stack web development project to explore:

- Django application architecture
- Database models and relationships
- User authentication and authorization
- CRUD operations
- File and image handling
- Social networking functionality
- Responsive frontend development

## 🚧 Future Improvements

- Real-time messaging
- Real-time notifications
- Advanced feed recommendations
- More comprehensive automated testing
- Production deployment
- Improved accessibility

## 👩‍💻 Author

**Betelhem Pawlos Kefyalew**

GitHub: [@betelhempawlos4-eng](https://github.com/betelhempawlos4-eng)

---

<p align="center">
  <strong>ConnectHub — Bringing People and Ideas Together.</strong>
</p>