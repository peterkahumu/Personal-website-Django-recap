from django.shortcuts import render
from django.http import HttpResponse
from datetime import date

from .utils import calculate_birthday, is_birthday

# Create your views here.
def homepage_view(request):
    return render(request, 'pages/homepage.html')

def about_page_view(request):
    today = date.today()
    birthday = date(2000, 1, 1) # change this to reflect your birthday.
    context = {
        "name" : "James",
        "age" : calculate_birthday(birthday=birthday, today=today),
        "isBirthday" : is_birthday(birthday=birthday, today=today),
        "skills": ["Web Development", "Software Development", "Mobile Development"]
        }
    return render(request, 'pages/about.html', context)