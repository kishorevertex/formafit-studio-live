from django.urls import path
from . import views


urlpatterns = [
    path("", views.welcome_view, name="welcome"),
    path("home/", views.home, name="home"),
    path('about/', views.about, name='about'),
    path('programs/', views.programs, name='programs'),
    path('contact/', views.contact, name='contact'),
    
]
