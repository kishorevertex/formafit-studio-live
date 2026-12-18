from workouts.models import WorkoutPlan, Exercise

exercise_data = {
    "Full Body Foundation": [
        ("Bodyweight Squat", "Legs", 3, 12, 60),
        ("Push Ups", "Chest", 3, 10, 60),
        ("Dumbbell Row", "Back", 3, 12, 60),
        ("Crunches", "Core", 3, 15, 45),
    ],
    "Beginner Muscle Builder": [
        ("Dumbbell Bench Press", "Chest", 3, 12, 60),
        ("Lat Pulldown", "Back", 3, 12, 60),
        ("Leg Press", "Legs", 3, 12, 60),
        ("Dumbbell Curl", "Biceps", 3, 12, 45),
    ],
    "Fat Loss & Conditioning": [
        ("Jumping Jacks", "Full Body", 3, 20, 30),
        ("Mountain Climbers", "Core", 3, 20, 30),
        ("Bodyweight Lunges", "Legs", 3, 12, 45),
        ("High Knees", "Cardio", 3, 20, 30),
    ],
    "Upper Body Strength": [
        ("Barbell Bench Press", "Chest", 4, 8, 90),
        ("Bent Over Row", "Back", 4, 10, 90),
        ("Shoulder Press", "Shoulders", 3, 10, 60),
        ("Triceps Pushdown", "Triceps", 3, 12, 45),
    ],
    "Lower Body Power": [
        ("Barbell Squat", "Quadriceps", 4, 8, 120),
        ("Romanian Deadlift", "Hamstrings", 4, 10, 90),
        ("Walking Lunges", "Legs", 3, 12, 60),
        ("Standing Calf Raise", "Calves", 3, 15, 45),
    ],
    "Push Day Hypertrophy": [
        ("Incline Bench Press", "Chest", 4, 10, 90),
        ("Dumbbell Shoulder Press", "Shoulders", 3, 12, 60),
        ("Lateral Raise", "Shoulders", 3, 15, 45),
        ("Overhead Triceps Extension", "Triceps", 3, 12, 45),
    ],
    "Pull Day Hypertrophy": [
        ("Pull Ups", "Back", 4, 8, 90),
        ("Seated Cable Row", "Back", 3, 12, 60),
        ("Face Pull", "Rear Delts", 3, 15, 45),
        ("Hammer Curl", "Biceps", 3, 12, 45),
    ],
    "Core & Functional Fitness": [
        ("Reverse Crunch", "Core", 3, 15, 45),
        ("Russian Twist", "Obliques", 3, 20, 45),
        ("Bird Dog", "Core", 3, 12, 30),
        ("Glute Bridge", "Glutes", 3, 15, 45),
    ],
    "Advanced Strength Builder": [
        ("Barbell Deadlift", "Back", 5, 5, 180),
        ("Front Squat", "Quadriceps", 4, 6, 120),
        ("Weighted Pull Up", "Back", 4, 6, 120),
        ("Close Grip Bench Press", "Triceps", 4, 8, 90),
    ],
    "Athletic Performance": [
        ("Box Jump", "Legs", 4, 8, 90),
        ("Kettlebell Swing", "Full Body", 4, 15, 60),
        ("Burpees", "Full Body", 3, 12, 60),
        ("Jump Squat", "Legs", 3, 10, 60),
    ],
}

created_count = 0

for plan_name, exercises in exercise_data.items():

    plan = WorkoutPlan.objects.get(name=plan_name)

    for name, muscle, sets, reps, rest in exercises:

        exercise, created = Exercise.objects.get_or_create(
            workout_plan=plan,
            name=name,
            defaults={
                "muscle_group": muscle,
                "sets": sets,
                "reps": reps,
                "rest_seconds": rest,
            },
        )

        if created:
            created_count += 1

print("New exercises added:", created_count)
print("Total workout plans:", WorkoutPlan.objects.count())
print("Total exercises:", Exercise.objects.count())
