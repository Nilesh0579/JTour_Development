# JTour – Jharkhand Tourism Website

A Django-based tourism website designed to help users explore popular tourist destinations across Jharkhand, India.

**Live Website:** https://jtour-development.onrender.com

**GitHub Repository:** https://github.com/Nilesh0579/JTour_Development

---

## About the Project

JTour is a web-based tourism platform focused on promoting tourism in Jharkhand. It provides information about tourist destinations, including descriptions, locations, categories and images.

Users can explore destinations, create accounts, log in and submit booking requests. The website also provides an admin panel for managing destinations, gallery images, bookings and contact messages.

This project was developed as a BCA academic and portfolio project to demonstrate practical skills in Python, Django, frontend development and database management.

## Features

- **Homepage:** Introduction to Jharkhand tourism and featured destinations.
- **Destination Exploration:** Browse tourist destinations across Jharkhand.
- **Search and Filtering:** Find destinations using search and category filters.
- **Destination Details:** View descriptions, locations, entry fees and image galleries.
- **User Authentication:** User registration, login and logout.
- **Password Reset:** Password recovery functionality.
- **Booking System:** Submit booking requests and view booking information.
- **User Dashboard:** View booking statistics and booking records.
- **Contact Form:** Send messages and queries.
- **Admin Panel:** Manage destinations, gallery images, bookings and contact messages.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web application framework |
| HTML5 | Page structure |
| CSS3 | Website styling |
| JavaScript | Frontend interactions |
| SQLite | Local development database |
| PostgreSQL (Neon) | Production database |
| Cloudinary | Uploaded image storage |
| WhiteNoise | Static file serving |
| Gunicorn | Production application server |
| Render | Website hosting |
| Git and GitHub | Version control and source code management |

## Project Structure

```text
JTour/
│
├── JTour/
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
│
├── static/
│
├── fixtures/
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

*This is a simplified overview of the project structure.*

## Installation and Setup

Follow these steps to run JTour locally.

### 1. Clone the repository

```bash
git clone https://github.com/Nilesh0579/JTour_Development.git
```

### 2. Open the project directory

```bash
cd JTour_Development
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a local `.env` file and configure the required settings.

Required configuration may include:

- SECRET_KEY
- DEBUG
- DATABASE_URL (optional when using the local SQLite fallback)
- CLOUDINARY_CLOUD_NAME
- CLOUDINARY_API_KEY
- CLOUDINARY_API_SECRET

Never upload your `.env` file or secret credentials to GitHub.

### 7. Apply database migrations

```bash
python manage.py migrate
```

### 8. Create an administrator account (optional)

```bash
python manage.py createsuperuser
```

### 9. Run the development server

```bash
python manage.py runserver
```

Open the website:

http://127.0.0.1:8000/

## Admin Panel

The Django admin panel allows authorized administrators to manage website data.

Local admin URL:

http://127.0.0.1:8000/admin/

## Deployment

JTour is deployed using Render.

Production services:

- **Application Hosting:** Render
- **Database:** Neon PostgreSQL
- **Image Storage:** Cloudinary
- **Static Files:** WhiteNoise

Live Website: https://jtour-development.onrender.com

## Future Improvements

Possible future enhancements include:

- Online payment integration.
- Email notifications for booking updates.
- Interactive maps and route guidance.
- User reviews and destination ratings.
- Additional tourism destinations and information.

## Learning Outcomes

Through this project, I gained practical experience in:

- Python and Django web development.
- Database design and ORM operations.
- User authentication and authorization.
- Frontend development using HTML, CSS and JavaScript.
- Git and GitHub version control.
- Website deployment and environment configuration.

## Screenshots

### Homepage
![JTour Homepage](./Screenshot/home.png)

### Explore Destinations
![Explore Page](./Screenshot/explore.png)

### About
![Destination Details](./Screenshot/about.png)

### Login Page
![Login Page](./Screenshot/login.png)

### User Dashboard
![User Dashboard](./Screenshot/dashboard.png)

## Author

**Name:** Nilesh Kumar Kushwaha  
**Course:** Bachelor of Computer Applications (BCA)  
**College:** Mrs. KMPM Vocational College  
**Project:** JTour – Jharkhand Tourism Website

---

If you find this project useful, feel free to explore the repository and provide feedback.

**Thank you for visiting JTour!**