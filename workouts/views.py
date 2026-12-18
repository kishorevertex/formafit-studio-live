
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST

from .models import WorkoutPlan, WorkoutLog


@login_required(login_url='login')
def workout_list(request):

    plans = WorkoutPlan.objects.prefetch_related(
        'exercises'
    ).all()

    return render(
        request,
        'workouts/workout_list.html',
        {'plans': plans}
    )


@login_required(login_url='login')
@require_POST
def complete_workout(request, plan_id):

    plan = get_object_or_404(
        WorkoutPlan,
        id=plan_id
    )

    WorkoutLog.objects.create(
        user=request.user,
        workout_plan=plan
    )

    messages.success(
        request,
        f'{plan.name} completed successfully!'
    )

    return redirect('workout_list')
@login_required(login_url='login')
def workout_history(request):

    logs = WorkoutLog.objects.filter(
        user=request.user
    ).select_related(
        'workout_plan'
    ).order_by('-completed_at')

    return render(
        request,
        'workouts/workout_history.html',
        {'logs': logs}
    )