from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render

COURSES = [
    ('Algebra foundations', 'Beginner', 'Build confidence with expressions, equations, and patterns.'),
    ('Geometry essentials', 'Beginner', 'Explore shapes, angles, area, and the ideas behind proofs.'),
    ('Everyday percentages', 'All levels', 'Use percentages for discounts, growth, and everyday problems.'),
]


def home(request):
    print('helo')
    return render(request, 'learning/home.html', {'courses': COURSES})


def courses(request):
    print('helo')
    return render(request, 'learning/courses.html', {'courses': COURSES})


def lessons(request):
    return render(request, 'learning/lessons.html')


def quiz(request):
    tried = request.method == 'POST'
    correct = tried and request.POST.get('answer', '').strip() == '12'
    return render(request, 'learning/quiz.html', {'tried': tried, 'correct': correct})


def about(request):
    return render(request, 'learning/about.html')


def contact(request):
    return render(request, 'learning/contact.html', {'sent': request.method == 'POST'})


def signup(request):
    form = UserCreationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.save())
        return redirect('home')
    return render(request, 'learning/signup.html', {'form': form})
