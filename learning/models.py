from django.db import models


class QuizQuestion(models.Model):
    topic = models.CharField(max_length=100, default='Algebra')
    question_text = models.TextField()
    correct_answer = models.CharField(max_length=500)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['id']
        verbose_name = 'quiz question'
        verbose_name_plural = 'quiz questions'

    def __str__(self):
        return self.question_text
