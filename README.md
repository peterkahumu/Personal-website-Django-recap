# Personal Website

A Django-based personal website built as a recap/learning project. This project demonstrates fundamental Django concepts including views, templates, URL routing, utility functions, and PostgreSQL database integration.

## About This Project

This is a **recap repository** created to practice and solidify Django development skills. It implements a simple personal website with a homepage and about page, featuring dynamic content rendering and basic template design.

## Features

- **Homepage**: Welcoming landing page with a hero section and quick links
- **About Page**: Personal information page with dynamically calculated age and birthday detection
- **Utility Functions**: Reusable date calculation functions for age and birthday checking
- **PostgreSQL Integration**: Configured to use PostgreSQL as the database backend
- **Environment-based Configuration**: Uses `.env` file for sensitive settings

## Tech Stack

- **Framework**: Django 5.2.7
- **Language**: Python 3.x
- **Database**: PostgreSQL
- **Environment Management**: python-dotenv

## Project Structure

```
personal_website/
├── manage.py                      # Django management script
├── personal_website/              # Project configuration
│   ├── settings.py               # Django settings
│   ├── urls.py                   # Root URL configuration
│   ├── wsgi.py                   # WSGI config
│   └── asgi.py                   # ASGI config
└── pages/                        # Main application
    ├── views.py                  # View functions
    ├── urls.py                   # App URL patterns
    ├── utils.py                  # Utility functions
    ├── templates/pages/          # HTML templates
    │   ├── homepage.html
    │   └── about.html
    └── migrations/               # Database migrations
```

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- PostgreSQL installed and running
- pip (Python package manager)

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/peterkahumu/Personal-website-Django-recap.git
cd personal_website
```

**2. Create a virtual environment**

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

**3. Install dependencies**

```bash
pip install django python-dotenv psycopg2-binary
```

**4. Set up environment variables**

Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
DB_NAME=personal_website_db
DB_USER=your_db_user
DB_PASSWORD=your_db_password
DB_HOST=localhost
DB_PORT=5432
```

**5. Create the PostgreSQL database**

```bash
# Log into PostgreSQL
psql -U postgres

# Create the database
CREATE DATABASE personal_website_db;

# Exit psql
\q
```

**6. Run migrations**

```bash
python manage.py migrate
```

**7. Create a superuser (optional)**

```bash
python manage.py createsuperuser
```

## Running the Project

**Start the development server:**

```bash
python manage.py runserver
```

The site will be available at `http://127.0.0.1:8000/`

### Available Routes

- `/` - Homepage
- `/about/` - About page
- `/admin/` - Django admin interface (requires superuser)

## Testing

The project includes a comprehensive test suite covering views and utility functions.

**Run all tests:**

```bash
python manage.py test
```

**Run tests for the pages app only:**

```bash
python manage.py test pages
```

**Run tests with detailed output:**

```bash
python manage.py test pages --verbosity=2
```

**Test Coverage:**
- Homepage view status code verification
- About page view status code verification
- Age calculation before, on, and after birthday
- Birthday detection (true and false cases)

See [pages/tests.py](pages/tests.py) for the complete test implementation.

## Key Learning Points

This recap project demonstrates:

1. **Django Project Setup**: Proper project structure and configuration
2. **URL Routing**: Mapping URLs to views using `urlpatterns`
3. **Template Rendering**: Using Django's template engine to render HTML
4. **Context Data**: Passing dynamic data from views to templates
5. **Utility Functions**: Separating business logic into reusable, parameterized functions
6. **Environment Variables**: Securing sensitive configuration with `.env`
7. **PostgreSQL Integration**: Connecting Django to a PostgreSQL database
8. **Date Handling**: Working with Python's `datetime` module for age calculation and birthday detection
9. **Test-Driven Development**: Writing comprehensive unit tests for views and utilities
10. **Function Refactoring**: Improving code flexibility by accepting parameters instead of hardcoding values

## Development Notes

- Templates use inline CSS for simplicity (no external CSS framework)
- The about page dynamically calculates age based on the birthday provided by the user. Change this in [views.py](pages/views.py) under the `about_page_view` function (default: January 1, 2000)
- Birthday detection checks if today matches the birthday date
- Environment variables are loaded using `python-dotenv`
- Comprehensive test suite included with view and utility function tests

## Future Enhancements

Potential improvements for continued learning:

- Add a blog app with posts and comments
- Implement a contact form with email functionality
- Add static file handling for CSS/JS
- Create a projects portfolio section
- Add user authentication features
- Implement API endpoints with Django REST Framework
- Add automated tests for views and utilities

## License

Find more details in [LICENSE](LICENSE)
