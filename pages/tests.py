from django.test import SimpleTestCase

from datetime import date
from .utils import calculate_age, is_birthday
# Create your tests here.
class HomePageTests(SimpleTestCase):
    def test_url_exists_at_correct_location(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

class AboutPageTessts(SimpleTestCase):
    def test_url_exists_at_correct_location(self):
        response  = self.client.get('/about/')
        self.assertEqual(response.status_code, 200)

class UtilityTests(SimpleTestCase):
    def setUp(self):
        self.test_birthday = date(2000, 10, 10)

    def test_calculate_age_before_birthday(self):       
        test_today = date(2025, 10, 9)
        age = calculate_age(self.test_birthday, test_today)
        self.assertEqual(age, 24)
        
    def test_calculate_age_on_birthday(self):
        test_today = date(2025, 10, 10)
        age = calculate_age(self.test_birthday, test_today)
        self.assertEqual(age, 25)

    def test_calculate_age_after_birthday(self):
        test_today = date(2025, 10, 11)
        age = calculate_age(self.test_birthday, test_today)
        self.assertEqual(age, 25)
    
    def test_is_birthday_true(self):
        test_today = date(2025, 10, 10)
        result = is_birthday(self.test_birthday, test_today)
        self.assertTrue(result)

    def test_is_birthday_false(self):
        test_today = date(2025, 10, 13)
        result = is_birthday(self.test_birthday, test_today)
        self.assertFalse(result)