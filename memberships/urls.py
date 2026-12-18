from django.urls import path
from . import views


urlpatterns = [
    path(
        '',
        views.membership_plans,
        name='membership_plans'
    ),
    path(
        'enroll/<int:plan_id>/',
        views.enroll_membership,
        name='enroll_membership'
    ),
    path(
        'check-in/',
        views.gym_check_in,
        name='gym_check_in'
    ),
    path(
        'checkout/<int:plan_id>/',
        views.payment_checkout,
        name='payment_checkout'
    ),
    
    path(
        'checkout/<int:plan_id>/process/',
        views.process_demo_payment,
        name='process_demo_payment'
    ),
]
