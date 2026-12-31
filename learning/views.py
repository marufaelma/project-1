from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.http import Http404
from django.shortcuts import redirect, render
from django.urls import reverse
from .models import QuizQuestion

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
    questions = [
        {
            'id': f'saved-{question.pk}',
            'topic': question.topic,
            'question_text': question.question_text,
            'correct_answer': question.correct_answer,
            'admin_change_url': reverse(
                'admin:learning_quizquestion_change', args=[question.pk]
            ),
        }
        for question in QuizQuestion.objects.filter(is_active=True)
    ]
    result_question_id = None
    correct = None

    if request.method == 'POST':
        question_id = request.POST.get('question_id')
        question = next(
            (item for item in questions if item['id'] == question_id),
            None,
        )
        if question is None:
            raise Http404

        result_question_id = question['id']
        correct = (
            request.POST.get('answer', '').strip().casefold()
            == question['correct_answer'].strip().casefold()
        )

    return render(request, 'learning/quiz.html', {
        'questions': questions,
        'result_question_id': result_question_id,
        'correct': correct,
    })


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
