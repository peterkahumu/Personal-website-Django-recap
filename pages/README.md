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

### `calculate_age(birthday: date, today: date) -> int`

Calculates the current age based on a provided birthday date.

**Parameters**:
- `birthday` (date): The user's birthday as a date object
- `today` (date): The current date

**Returns**: 
- `int`: Current age in years

**Logic**:
- Calculates age by subtracting birth year from current year
- Accounts for whether the birthday has occurred this year using tuple comparison
- Uses month/day tuple comparison to determine if birthday has passed

**Example**:
```python
from datetime import date
from pages.utils import calculate_age

today = date.today()
birthday = date(2000, 1, 1)  # Change to your birthday: date(year, month, day)
age = calculate_age(birthday, today)
print(f"Current age: {age}")
```

### `is_birthday(birthday: date, today: date) -> bool`

Checks if today is the person's birthday.

**Parameters**:
- `birthday` (date): The user's birthday as a date object
- `today` (date): The current date

**Returns**:
- `bool`: True if today's month and day match the birthday, False otherwise

**Example**:
```python
from datetime import date
from pages.utils import is_birthday

today = date.today()
birthday = date(2000, 1, 1)  # Change to your birthday: date(year, month, day)
if is_birthday(birthday, today):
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

**In `views.py`**:

Change the birthday date in `about_page_view()`:
```python
birthday = date(2000, 1, 1)  # Change to your birthday: date(year, month, day)
```

Update the context dictionary in `about_page_view()`:
```python
context = {
    "name": "Your Name",  # Change name
    "age": calculate_age(birthday=birthday, today=today),
    "isBirthday": is_birthday(birthday=birthday, today=today),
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

The app includes comprehensive unit tests in `tests.py` covering views and utility functions.

### Test Classes

#### `HomePageTests(SimpleTestCase)`
Tests the homepage view.
- `test_url_exists_at_correct_location`: Verifies homepage returns 200 status

#### `AboutPageTests(SimpleTestCase)`
Tests the about page view.
- `test_url_exists_at_correct_location`: Verifies about page returns 200 status

#### `UtilityTests(SimpleTestCase)`
Comprehensive tests for utility functions with multiple scenarios.

**Test Cases**:
- `test_calculate_age_before_birthday`: Verifies age calculation when current date is before birthday in the year
- `test_calculate_age_on_birthday`: Verifies age calculation on the exact birthday
- `test_calculate_age_after_birthday`: Verifies age calculation after birthday has passed
- `test_is_birthday_true`: Verifies birthday detection returns True on birthday
- `test_is_birthday_false`: Verifies birthday detection returns False on non-birthday

**Test Setup**:
```python
from django.test import SimpleTestCase
from datetime import date
from .utils import calculate_age, is_birthday

class UtilityTests(SimpleTestCase):
    def setUp(self):
        self.test_birthday = date(2000, 10, 10)

    def test_calculate_age_before_birthday(self):       
        test_today = date(2025, 10, 9)
        age = calculate_age(self.test_birthday, test_today)
        self.assertEqual(age, 24)  # Birthday hasn't occurred yet this year
        
    def test_calculate_age_on_birthday(self):
        test_today = date(2025, 10, 10)
        age = calculate_age(self.test_birthday, test_today)
        self.assertEqual(age, 25)  # It's the birthday!
```

### Running Tests

Run all tests for the pages app:
```bash
python manage.py test pages
```

Run specific test class:
```bash
python manage.py test pages.tests.UtilityTests
```

Run a specific test method:
```bash
python manage.py test pages.tests.UtilityTests.test_calculate_age_on_birthday
```

Run tests with verbose output:
```bash
python manage.py test pages --verbosity=2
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
