from django.urls import path
from .views import homepage_view, about_page_view

urlpatterns = [
    path('', homepage_view, name='home'),
    path('about/', about_page_view, name='about'),
]