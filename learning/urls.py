from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('courses/', views.courses, name='courses'),
    path('lessons/', views.lessons, name='lessons'),
    path('quiz/', views.quiz, name='quiz'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('signup/', views.signup, name='signup'),
    path(
        'login/',
        auth_views.LoginView.as_view(template_name='learning/auth.html'),
        name='login_shortcut',
    ),
    path('logout/', auth_views.LogoutView.as_view(), name='logout_shortcut'),
]
