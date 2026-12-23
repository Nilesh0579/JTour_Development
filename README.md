# JTour – Explore Jharkhand

**JTour** is a Django-based tourism website designed to promote tourism in Jharkhand, India. It helps visitors explore popular tourist destinations, view destination details and images, and book trips online.

The project aims to provide a simple and user-friendly platform for discovering the natural beauty, religious places, waterfalls, wildlife sanctuaries, dams, and hill stations of Jharkhand.

**Live Website:** https://jtour-development.onrender.com

---

## Project Overview

JTour is developed using Python and Django. It provides an interactive platform where users can explore tourist destinations, create accounts, log in, book destinations, and manage their bookings.

The website also includes an admin panel for managing destinations, bookings, users, and contact messages.

This project was developed as a portfolio project to demonstrate practical knowledge of Python full-stack web development.

## Features

### 1. User Authentication
- User registration and login.
- Logout functionality.
- Email-based password reset.
- Secure password management using Django authentication.

### 2. Destination Exploration
- Browse tourist destinations across Jharkhand.
- Search destinations.
- Filter destinations by category.
- View destination descriptions, locations, and entry fees.
- View destination image galleries.

### 3. Booking Management
- Book tourist destinations.
- Select travel dates.
- Specify the number of visitors.
- Generate booking confirmation IDs.
- View booking history.
- Track booking status: Pending, Confirmed, or Cancelled.

### 4. User Dashboard
- View total bookings.
- View pending bookings.
- View confirmed bookings.
- View cancelled bookings.
- Manage personal booking information.

### 5. Contact System
- Contact form for visitor enquiries.
- Store contact messages in the database.
- Admin can manage contact messages.

### 6. Admin Panel
- Manage tourist destinations.
- Add and manage destination images.
- Manage bookings.
- Manage users.
- Manage contact messages.

### 7. Email Integration
- Password reset through email.
- Transactional email delivery using Brevo API.
- Django Anymail integration for connecting Django with Brevo.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Backend web framework |
| HTML5 | Website structure |
| CSS3 | Website styling |
| JavaScript | Frontend interactivity |
| PostgreSQL | Production database |
| SQLite | Local development database |
| Cloudinary | Media and image storage |
| Brevo API | Transactional email delivery |
| Django Anymail | Email API integration |
| WhiteNoise | Static file serving |
| Gunicorn | Production WSGI server |
| Git & GitHub | Version control |
| Render | Website hosting |

---

## Project Structure

```text
JTour/
│
├── JTour/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── core/
│   ├── migrations/
│   ├── templates/
│   ├── static/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── static/
│   └── images/
│
├── media/
│   └── Destination/
│
├── screenshots/
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

*Note: This is a simplified overview of the main project directories.*

---

## Installation and Setup

Follow these steps to run JTour on your local computer.

### 1. Clone the Repository

```bash
git clone https://github.com/Nilesh0579/JTour_Development.git
```

### 2. Navigate to the Project Directory

```bash
cd JTour_Development
```

Navigate into the directory containing `manage.py` if your repository has an additional nested project folder.

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the directory containing `manage.py`.

Configure the required variables according to your Django settings:

```env
SECRET_KEY=your_django_secret_key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
DATABASE_URL=your_database_url
BREVO_API_KEY=your_brevo_api_key
DEFAULT_FROM_EMAIL=your_verified_sender_email
```

Configure Cloudinary credentials as required by your project's Cloudinary settings.

**Important:** Never upload your `.env` file, API keys, database credentials, or secret keys to GitHub.

### 7. Apply Database Migrations

```bash
python manage.py migrate
```

### 8. Create an Admin Account

```bash
python manage.py createsuperuser
```

### 9. Run the Development Server

```bash
python manage.py runserver
```

Open the following address in your browser:

http://127.0.0.1:8000/

---

## Database Models

The main database models include:

| Model | Purpose |
|---|---|
| User | Stores user account information |
| Destination | Stores tourist destination details |
| DestinationImage | Stores additional destination gallery images |
| Booking | Stores user booking information |
| ContactMessage | Stores contact form messages |

The project uses SQLite for local development and PostgreSQL for production hosting.

---

## Email Configuration

JTour uses **Brevo API with Django Anymail** for transactional email delivery.

The email integration is used for password-reset functionality.

The production configuration uses:

- Brevo API v3.
- Django Anymail.
- Environment-based API key configuration.
- A verified sender email address.

API credentials are stored securely in the hosting environment and are not included in the source code.

---

## Deployment

JTour is deployed using Render.

### Production Technologies

- **Hosting:** Render
- **Database:** Neon PostgreSQL
- **Media Storage:** Cloudinary
- **Static Files:** WhiteNoise
- **Application Server:** Gunicorn
- **Email Service:** Brevo API

### Deployment Build Command

```bash
pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate --noinput
```

### Start Command

```bash
gunicorn JTour.wsgi:application
```

### Live Website

https://jtour-development.onrender.com

**Note:** The free hosting plan may put the website to sleep after inactivity. The first request after sleeping can take some time to load.

---

## Security

The project follows basic security practices:

- Django authentication system.
- Password hashing through Django.
- Environment variables for sensitive credentials.
- `.env` excluded from GitHub.
- Production `DEBUG=False`.
- Configured allowed hosts and CSRF trusted origins.
- Secure database connection configuration.

---

## Future Improvements

Possible future enhancements include:

- Online payment integration.
- Booking cancellation and modification features.
- Advanced destination filtering.
- User reviews and ratings.
- Interactive maps and navigation.
- Improved mobile responsiveness.
- More tourism destinations across Jharkhand.

---

## Learning Outcomes

Through this project, I gained practical experience in:

- Python and Django development.
- Full-stack web development.
- Database design and management.
- User authentication and authorization.
- CRUD operations.
- REST/API-based email integration.
- Cloud database configuration.
- Media and static file management.
- Website deployment.
- Git and GitHub version control.

---
## Screenshots

### 1. Home Page
The landing page of JTour, introducing the tourism experience of Jharkhand.

![Home Page](./Screenshot/home.png)

### 2. Explore Destinations
Browse and discover tourist destinations across Jharkhand.

![Explore Page](./Screenshot/explore.png)

### 4. User Authentication
User registration and login functionality.

![Login Page](./Screenshot/login.png)

### 5. User Dashboard
View booking statistics and manage personal bookings.

![Dashboard](./Screenshot/dashboard.png)

### 6. Admin Panel
Manage destinations, bookings, users, and contact messages.

![Admin Panel](./Screenshot/Admin.png)

## Author

**Nilesh Kumar Kushwaha**

BCA Student | Aspiring Python Full-Stack Developer

GitHub: https://github.com/Nilesh0579

---

## Acknowledgement

JTour is developed as a learning and portfolio project to promote the tourism potential of Jharkhand and demonstrate practical full-stack web development skills.

**Explore Jharkhand with JTour!**