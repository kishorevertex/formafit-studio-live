from django.conf import settings
from django.core.mail import send_mail
from django.db import transaction
import logging
from django.http import HttpResponseNotAllowed
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.utils import timezone

from .models import MembershipPlan, MemberSubscription, Attendance, Payment

def membership_plans(request):

    plans = MembershipPlan.objects.filter(
        is_active=True
    ).order_by('price')

    return render(
        request,
        'memberships/plans.html',
        {'plans': plans}
    )

@login_required(login_url='login')
@require_POST
def enroll_membership(request, plan_id):

    plan = get_object_or_404(
        MembershipPlan,
        id=plan_id,
        is_active=True
    )

    today = timezone.localdate()

    existing_subscription = MemberSubscription.objects.filter(
        user=request.user,
        start_date__lte=today,
        end_date__gt=today
    ).exists()

    if existing_subscription:
        messages.warning(
            request,
            'You already have an active membership.'
        )
        return redirect('membership_plans')

    # Send the member to the demo checkout.
    # Do not activate a membership here.
    return redirect('payment_checkout', plan_id=plan.id)


@login_required(login_url='login')
@require_POST
def gym_check_in(request):

    today = timezone.localdate()

    active_membership = MemberSubscription.objects.filter(
        user=request.user,
        start_date__lte=today,
        end_date__gt=today
    ).exists()

    if not active_membership:
        messages.warning(
            request,
            'You need an active membership to check in.'
        )
        return redirect('dashboard')

    attendance, created = Attendance.objects.get_or_create(
        user=request.user,
        date=today
    )

    if created:
        messages.success(
            request,
            'Gym check-in successful!'
        )
    else:
        messages.info(
            request,
            'You have already checked in today.'
        )

    return redirect('dashboard')

@login_required(login_url='login')
def payment_checkout(request, plan_id):

    plan = get_object_or_404(
        MembershipPlan,
        id=plan_id,
        is_active=True
    )

    today = timezone.localdate()

    existing_subscription = MemberSubscription.objects.filter(
        user=request.user,
        start_date__lte=today,
        end_date__gt=today
    ).exists()

    if existing_subscription:
        messages.warning(
            request,
            "You already have an active membership."
        )
        return redirect("membership_plans")

    return render(
        request,
        "memberships/checkout.html",
        {
            "plan": plan
        }
    )


@login_required(login_url='login')
@require_POST
def process_demo_payment(request, plan_id):

    plan = get_object_or_404(
        MembershipPlan,
        id=plan_id,
        is_active=True
    )

    action = request.POST.get("action")

    if action not in ("success", "failed", "cancelled"):
        messages.error(request, "Invalid demo payment action.")
        return redirect("payment_checkout", plan_id=plan.id)

    with transaction.atomic():

        user = request.user

        today = timezone.localdate()

        active_membership = MemberSubscription.objects.filter(
            user=user,
            start_date__lte=today,
            end_date__gt=today
        ).exists()

        if active_membership:
            messages.warning(
                request,
                "You already have an active membership."
            )
            return redirect("dashboard")

        # Save the simulated transaction.
        payment = Payment.objects.create(
            user=user,
            plan=plan,
            amount=plan.price,
            status=action,
            completed_at=timezone.now()
        )

        if action == "success":
            MemberSubscription.objects.create(
                user=user,
                plan=plan
            )

            
        transaction.on_commit(
            lambda payment_id=payment.pk:
                send_demo_payment_email(payment_id)
        )


    if action == "success":
        messages.success(
            request,
            f"Demo payment successful! "
            f"Your {plan.name} membership is now active. "
            f"Reference: {payment.transaction_id}"
        )
        return redirect("dashboard")

    if action == "failed":
        messages.error(
            request,
            "Demo payment failed. No membership was activated."
        )

    else:
        messages.info(
            request,
            "Demo payment cancelled. No membership was activated."
        )

    return redirect("membership_plans")

logger = logging.getLogger(__name__)


def send_demo_payment_email(payment_id):
    """Send the admin a demo payment notification."""

    try:
        payment = Payment.objects.select_related(
            "user", "plan"
        ).get(pk=payment_id)

        subject = (
            f"FormaFit Studio - Demo Payment "
            f"{payment.get_status_display()}"
        )

        message = (
            "FORMAFIT STUDIO - DEMO PAYMENT\n\n"
            f"Member: {payment.user.username}\n"
            f"Email: {payment.user.email}\n"
            f"Membership: {payment.plan.name}\n"
            f"Amount: INR {payment.amount}\n"
            f"Status: {payment.get_status_display()}\n"
            f"Transaction ID: {payment.transaction_id}\n\n"
            "This is a simulated payment.\n"
            "No real money was charged."
        )

        send_mail(
            subject=subject,
            message=message,
            from_email=settings.MAILERS["default"]["OPTIONS"]["username"],
            recipient_list=[
                settings.CONTACT_NOTIFICATION_EMAIL
            ],
            fail_silently=False,
        )

    except Exception:
        logger.exception(
            "FormaFit demo payment email notification failed."
        )

