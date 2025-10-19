# Pages App

The `pages` app is the main application in this Django project, responsible for rendering the homepage and about page. This app demonstrates core Django concepts including views, URL routing, template rendering, and utility functions.

## App Structure

```
pages/
├── __init__.py              # Python package marker
├── admin.py                 # Django admin configuration
├── apps.py                  # App configuration
├── models.py                # Database models (currently empty)
├── views.py                 # View functions
├── urls.py                  # URL routing for this app
├── utils.py                 # Utility/helper functions
├── tests.py                 # Unit tests
├── migrations/              # Database migration files
└── templates/pages/         # HTML templates
    ├── homepage.html        # Homepage template
    └── about.html           # About page template
```

## Views (`views.py`)

The app contains two main views:

### `homepage_view(request)`

Renders the homepage template.

**URL**: `/`  
**Template**: `pages/homepage.html`  
**Context**: None  
**Purpose**: Display the main landing page with hero section and quick links

### `about_page_view(request)`

Renders the about page with dynamic context data.

**URL**: `/about/`  
**Template**: `pages/about.html`  
**Context**:
- `name` (str): The person's name ("James")
- `age` (int): Dynamically calculated current age
- `isBirthday` (bool): True if today is the person's birthday
- `skills` (list): List of skills/expertise areas

**Purpose**: Display personal information with age calculation and birthday detection

## Utility Functions (`utils.py`)

Reusable helper functions for date calculations:

### `calculate_birthday(today: date) -> int`

Calculates the current age based on a hardcoded birthday.

**Parameters**:
- `today` (date): The current date

**Returns**: 
- `int`: Current age in years

**Logic**:
- Birthday is hardcoded as August 18, 2004
- Accounts for whether the birthday has occurred this year
- Uses tuple comparison for month/day check

**Example**:
```python
from datetime import date
from pages.utils import calculate_birthday

today = date.today()
age = calculate_birthday(today)
print(f"Current age: {age}")
```

### `is_birthday(today: date) -> bool`

Checks if today is the person's birthday.

**Parameters**:
- `today` (date): The current date

**Returns**:
- `bool`: True if today matches the birthday (August 18), False otherwise

**Example**:
```python
from datetime import date
from pages.utils import is_birthday

today = date.today()
if is_birthday(today):
    print("Happy Birthday!")
```

## URL Configuration (`urls.py`)

Maps URL patterns to view functions:

```python
urlpatterns = [
    path('', homepage_view, name='home'),
    path('about/', about_page_view, name='about'),
]
```

**Routes**:
- `/` → `homepage_view` (named 'home')
- `/about/` → `about_page_view` (named 'about')

## Templates

### `homepage.html`

A self-contained homepage template with:
- Responsive design using inline CSS
- Hero section with avatar and introduction
- Call-to-action buttons
- Three-column card section for Projects, Blog, and Contact
- Mobile-first responsive grid layout

**Features**:
- CSS variables for theming
- Flexbox and Grid layout
- Media queries for responsive design
- Accessible semantic HTML

### `about.html`

A personal about page template with:
- Header section with avatar and introduction
- Background and work sections
- Contact information placeholder
- Profile sidebar with metadata
- Link back to homepage

**Features**:
- Consistent styling with homepage
- Two-column responsive layout
- Accessible ARIA labels
- Semantic HTML structure

## Template Context Usage

To use the context data in `about.html`, you can access variables like:

```html
<h1>{{ name }}</h1>
<p>Age: {{ age }}</p>

{% if isBirthday %}
    <p>🎉 Happy Birthday!</p>
{% endif %}

<ul>
    {% for skill in skills %}
        <li>{{ skill }}</li>
    {% endfor %}
</ul>
```

## Customization Guide

### Updating Personal Information

**In `utils.py`**:
Change the birthday date in `calculate_birthday()` and `is_birthday()`:
```python
birthday = date(2004, 8, 18)  # Change year, month, day
```

**In `views.py`**:
Update the context dictionary in `about_page_view()`:
```python
context = {
    "name": "Your Name",  # Change name
    "age": calculate_birthday(today),
    "isBirthday": is_birthday(today),
    "skills": ["Skill 1", "Skill 2", "Skill 3"]  # Update skills
}
```

**In templates**:
- Update avatar initials in the `.avatar` div
- Modify copy text, links, and sections as needed
- Customize CSS variables in the `<style>` tag

### Adding New Views

1. Define the view function in `views.py`
2. Import the view in `urls.py`
3. Add a new path to `urlpatterns`
4. Create the corresponding template in `templates/pages/`

Example:
```python
# In views.py
def contact_view(request):
    return render(request, 'pages/contact.html')

# In urls.py
from .views import homepage_view, about_page_view, contact_view

urlpatterns = [
    path('', homepage_view, name='home'),
    path('about/', about_page_view, name='about'),
    path('contact/', contact_view, name='contact'),
]
```

## Testing

Unit tests can be added to `tests.py`. Example test structure:

```python
from django.test import TestCase, Client
from datetime import date
from .utils import calculate_birthday, is_birthday

class UtilityTests(TestCase):
    def test_calculate_birthday(self):
        test_date = date(2025, 10, 19)
        age = calculate_birthday(test_date)
        self.assertEqual(age, 21)
    
    def test_is_birthday(self):
        birthday_date = date(2025, 8, 18)
        self.assertTrue(is_birthday(birthday_date))

class ViewTests(TestCase):
    def setUp(self):
        self.client = Client()
    
    def test_homepage_view(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
    
    def test_about_view(self):
        response = self.client.get('/about/')
        self.assertEqual(response.status_code, 200)
```

Run tests with:
```bash
python manage.py test pages
```

## Key Learning Concepts

This app demonstrates:

1. **Function-based views**: Simple view functions that return HTTP responses
2. **Template rendering**: Using `render()` to combine templates with context
3. **Context data**: Passing Python variables to templates
4. **URL routing**: Mapping URL patterns to view functions
5. **Utility functions**: Separating business logic from views
6. **Date manipulation**: Working with Python's `datetime` module
7. **Template logic**: Using Django template tags (if, for)
8. **Inline styling**: Self-contained templates without external CSS dependencies

## Future Improvements

Potential enhancements for this app:

- Create a base template to extend (reduce code duplication)
- Move inline CSS to external stylesheet
- Add form handling for a contact form
- Implement class-based views
- Add pagination for blog posts
- Create model for dynamic content storage
- Add comprehensive test coverage
- Implement caching for improved performance
