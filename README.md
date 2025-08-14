# FoodieExpress - Django Restaurant Ordering & Delivery System

FoodieExpress is a complete restaurant ordering and delivery platform
built with Django.\
It includes user authentication, profile management, restaurant
management, menu display, ordering system, and dashboard.

## Features

### 1. User Authentication

-   Sign up, login, and logout
-   Profile creation and editing
-   Avatar (profile picture) upload
-   Secure password hashing

### 2. Restaurant Management

-   Add and manage restaurants
-   Restaurant details page
-   CRUD operations for restaurant data

### 3. Menu Management

-   Add menu items to restaurants
-   Display menu by restaurant
-   Categorize menu items

### 4. Order Management

-   Place orders from restaurants
-   View order history
-   Track order status

### 5. Dashboard

-   Admin dashboard for managing all features
-   Restaurant owner dashboard for tracking orders
-   Statistics and analytics

### 6. Templates

-   `base.html` with conditional navigation (authenticated & guest
    views)
-   User profile templates
-   Restaurant and menu templates
-   Dashboard templates

## Installation

### 1. Clone the repository

``` bash
git clone https://github.com/zainchodry/FoodieExpress-django.git
cd FoodieExpress-django
```

### 2. Create and activate virtual environment

``` bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate    # Windows
```

### 3. Install dependencies

``` bash
pip install -r requirements.txt
```

### 4. Run migrations

``` bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create superuser

``` bash
python manage.py createsuperuser
```

### 6. Run development server

``` bash
python manage.py runserver
```

## Project Structure

    FoodieExpress/
    │
    ├── accounts/         # User authentication & profiles
    ├── restaurants/      # Restaurant management
    ├── menu/             # Menu items management
    ├── dashboard/        # Admin & owner dashboards
    ├── templates/        # HTML templates for all apps
    ├── static/           # CSS, JS, Images
    ├── manage.py
    └── requirements.txt

## API Endpoints

-   `/login/` - Login page
-   `/signup/` - Registration page
-   `/logout/` - Logout
-   `/profile/` - View profile
-   `/profile/edit/` - Edit profile
-   `/restaurants/` - List restaurants
-   `/menu/<id>/` - View menu items
-   `/dashboard/` - View dashboard

## Technologies Used

-   **Backend**: Django
-   **Frontend**: HTML, CSS, Bootstrap
-   **Database**: SQLite (Development), PostgreSQL (Production)
-   **Authentication**: Django Auth
-   **Media Storage**: Local (Development), S3/Cloud (Production)

## Author

Developed by **Your Name**\
GitHub: [yourusername](https://github.com/zainchodry)

## License

This project is licensed under the MIT License.