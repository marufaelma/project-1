from django.contrib import admin
from .models import QuizQuestion


@admin.register(QuizQuestion)
class QuizQuestionAdmin(admin.ModelAdmin):
    list_display = ('question_text', 'topic', 'is_active')
    list_display_links = ('question_text',)
    list_filter = ('is_active', 'topic')
    search_fields = ('question_text', 'topic')
