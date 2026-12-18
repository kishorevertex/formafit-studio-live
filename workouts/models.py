from django.db import models
from django.contrib.auth.models import User


class WorkoutPlan(models.Model):

    DIFFICULTY_CHOICES = [
        ('Beginner', 'Beginner'),
        ('Intermediate', 'Intermediate'),
        ('Advanced', 'Advanced'),
    ]

    name = models.CharField(max_length=150)

    description = models.TextField()

    goal = models.CharField(max_length=150)

    difficulty = models.CharField(
        max_length=20,
        choices=DIFFICULTY_CHOICES,
        default='Beginner'
    )

    duration_weeks = models.PositiveIntegerField(default=4)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Exercise(models.Model):

    workout_plan = models.ForeignKey(
        WorkoutPlan,
        on_delete=models.CASCADE,
        related_name='exercises'
    )

    name = models.CharField(max_length=150)

    muscle_group = models.CharField(max_length=100)

    sets = models.PositiveIntegerField(default=3)

    reps = models.PositiveIntegerField(default=12)

    rest_seconds = models.PositiveIntegerField(default=60)

    def __str__(self):
        return self.name


class WorkoutLog(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='workout_logs'
    )

    workout_plan = models.ForeignKey(
        WorkoutPlan,
        on_delete=models.CASCADE
    )

    completed_at = models.DateTimeField(auto_now_add=True)

    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.workout_plan.name}"
