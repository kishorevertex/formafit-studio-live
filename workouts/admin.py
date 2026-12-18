from django.contrib import admin
from .models import WorkoutPlan, Exercise, WorkoutLog


class ExerciseInline(admin.TabularInline):
    model = Exercise
    extra = 1


@admin.register(WorkoutPlan)
class WorkoutPlanAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'goal',
        'difficulty',
        'duration_weeks',
    )

    list_filter = ('difficulty',)

    search_fields = ('name', 'goal')

    inlines = [ExerciseInline]


@admin.register(Exercise)
class ExerciseAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'workout_plan',
        'muscle_group',
        'sets',
        'reps',
        'rest_seconds',
    )

    list_filter = ('muscle_group',)


@admin.register(WorkoutLog)
class WorkoutLogAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'workout_plan',
        'completed_at',
    )

    list_filter = ('completed_at',)
