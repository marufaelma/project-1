from django.db import migrations


def add_quiz_questions(apps, schema_editor):
    QuizQuestion = apps.get_model('learning', 'QuizQuestion')
    questions = [
        ('Algebra', 'Solve for x: x + 7 = 19', '12'),
        ('Algebra', 'Solve for x: x + 9 = 25', '16'),
        ('Algebra', 'Solve for x: x - 6 = 11', '17'),
        ('Algebra', 'Solve for x: x - 8 = 10', '18'),
        ('Algebra', 'Solve for x: 2x = 18', '9'),
        ('Algebra', 'Solve for x: 4x = 32', '8'),
        ('Algebra', 'Solve for x: 3x = 21', '7'),
        ('Algebra', 'Solve for x: x + 12 = 30', '18'),
        ('Algebra', 'Solve for x: x - 3 = 14', '17'),
        ('Algebra', 'Solve for x: 5x = 45', '9'),
    ]
    QuizQuestion.objects.bulk_create([
        QuizQuestion(
            topic=topic,
            question_text=question_text,
            correct_answer=answer,
        )
        for topic, question_text, answer in questions
    ])


class Migration(migrations.Migration):

    dependencies = [
        ('learning', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(add_quiz_questions, migrations.RunPython.noop),
    ]
