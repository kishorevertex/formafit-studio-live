
from django.urls import path
from . import views


urlpatterns = [
    path( '',views.workout_list,name='workout_list'),
    path( 'complete/<int:plan_id>/',views.complete_workout,name='complete_workout'),
    path('history/', views.workout_history, name='workout_history'),
]
