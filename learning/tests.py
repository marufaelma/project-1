import os
from io import StringIO

from django.test import TestCase
from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.urls import reverse
from unittest.mock import patch
from .models import QuizQuestion


class QuizTests(TestCase):
    def setUp(self):
        self.question = QuizQuestion.objects.create(
            topic='Algebra',
            question_text='Solve for x: x + 5 = 17',
            correct_answer='12',
        )

    def test_quiz_shows_active_questions(self):
        inactive = QuizQuestion.objects.create(
            question_text='Hidden question',
            correct_answer='answer',
            is_active=False,
        )

        response = self.client.get(reverse('quiz'))

        self.assertContains(response, self.question.question_text)
        self.assertNotContains(response, inactive.question_text)

    def test_quiz_includes_seeded_editable_questions(self):
        response = self.client.get(reverse('quiz'))

        self.assertGreaterEqual(len(response.context['questions']), 11)

    def test_quiz_checks_answer_from_question_record(self):
        response = self.client.post(reverse('quiz'), {
            'question_id': f'saved-{self.question.pk}',
            'answer': ' 12 ',
        })

        self.assertContains(response, "That's right! Nice work.")

    def test_quiz_rejects_wrong_answer(self):
        response = self.client.post(reverse('quiz'), {
            'question_id': f'saved-{self.question.pk}',
            'answer': '10',
        })

        self.assertContains(response, 'Not quite. Give it another try.')

    def test_staff_can_edit_questions_in_admin(self):
        user = get_user_model().objects.create_superuser(
            username='quiz-admin',
            email='admin@example.com',
            password='test-password',
        )
        self.client.force_login(user)

        change_url = reverse(
            'admin:learning_quizquestion_change', args=[self.question.pk]
        )
        response = self.client.get(change_url)

        self.assertEqual(response.status_code, 200)
        response = self.client.post(change_url, {
            'topic': 'Algebra',
            'question_text': 'Edited question',
            'correct_answer': '12',
            'is_active': 'on',
            '_save': 'Save',
        })

        self.assertEqual(response.status_code, 302)
        self.question.refresh_from_db()
        self.assertEqual(self.question.question_text, 'Edited question')

    def test_dashboard_edit_links_are_only_shown_to_staff(self):
        response = self.client.get(reverse('quiz'))
        self.assertNotContains(response, 'Edit this question in Dashboard')

        user = get_user_model().objects.create_superuser(
            username='quiz-admin',
            email='admin@example.com',
            password='test-password',
        )
        self.client.force_login(user)
        response = self.client.get(reverse('quiz'))
        self.assertContains(response, 'Edit this question in Dashboard')


class AdminBootstrapTests(TestCase):
    def test_environment_bootstrap_creates_admin_idempotently(self):
        variables = {
            'DJANGO_SUPERUSER_USERNAME': 'deploy-admin',
            'DJANGO_SUPERUSER_EMAIL': 'admin@example.com',
            'DJANGO_SUPERUSER_PASSWORD': 'deployment-test-password',
        }

        with patch.dict(os.environ, variables):
            call_command('ensure_admin_user', stdout=StringIO())
            call_command('ensure_admin_user', stdout=StringIO())

        user = get_user_model().objects.get(username='deploy-admin')
        self.assertTrue(user.is_superuser)
        self.assertTrue(user.check_password('deployment-test-password'))
