from .models import MembershipPlan, MemberSubscription, Attendance
from django.contrib import admin
from .models import MembershipPlan, MemberSubscription
from .models import Payment

@admin.register(MembershipPlan)
class MembershipPlanAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'price',
        'duration_days',
        'is_active',
    )

    list_filter = ('is_active',)

    search_fields = ('name',)


@admin.register(MemberSubscription)
class MemberSubscriptionAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'plan',
        'start_date',
        'end_date',
        'is_active',
    )

    list_filter = ('plan',)

    search_fields = ('user__username',)

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'date',
        'check_in_time',
    )

    list_filter = ('date',)

    search_fields = ('user__username',)

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "plan",
        "amount",
        "status",
        "transaction_id",
        "created_at",
        "completed_at",
    )

    list_filter = ("status", "plan", "created_at")

    search_fields = (
        "user__username",
        "transaction_id",
    )

    readonly_fields = (
        "transaction_id",
        "created_at",
        "completed_at",
    )
