from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import RegisterForm


def register_view(request):

    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Account created successfully! Please log in.'
            )

            return redirect('login')

    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {
        'form': form
    })

def login_view(request):

    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)

            messages.success(
                request,
                'Welcome back to FormaFit Studio!'
            )

            return redirect('home')

        messages.error(
            request,
            'Invalid username or password.'
        )

    return render(request, 'accounts/login.html')


def logout_view(request):

    if request.method == 'POST':
        logout(request)
        return redirect('login')

    return redirect('home')


@login_required(login_url='login')
def dashboard_view(request):

    from workouts.models import WorkoutLog

    workout_count = WorkoutLog.objects.filter(
        user=request.user
    ).count()

    context = {
        'membership': 'Not enrolled',
        'workout_count': workout_count,
        'attendance_count': 0,
    }

    return render(
        request,
        'accounts/dashboard.html',
        context
    )


@login_required(login_url='login')
def dashboard_view(request):

    from django.utils import timezone
    from workouts.models import WorkoutLog
    from memberships.models import MemberSubscription, Attendance

    today = timezone.localdate()

    # Count completed workouts
    workout_count = WorkoutLog.objects.filter(
        user=request.user
    ).count()

    # Count gym attendance
    attendance_count = Attendance.objects.filter(
        user=request.user
    ).count()

    # Find active membership
    subscription = MemberSubscription.objects.filter(
        user=request.user,
        start_date__lte=today,
        end_date__gt=today
    ).select_related(
        'plan'
    ).order_by('-start_date').first()

    membership = (
        subscription.plan.name
        if subscription
        else 'Not enrolled'
    )

    # Check today's attendance
    checked_in_today = Attendance.objects.filter(
        user=request.user,
        date=today
    ).exists()

    context = {
        'membership': membership,
        'workout_count': workout_count,
        'attendance_count': attendance_count,
        'checked_in_today': checked_in_today,
        'has_active_membership': subscription is not None,
    }

    return render(
        request,
        'accounts/dashboard.html',
        context
    )


