from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta


class MembershipPlan(models.Model):

    name = models.CharField(max_length=100)

    description = models.TextField()

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    duration_days = models.PositiveIntegerField(
        default=30
    )

    benefits = models.TextField()

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class MemberSubscription(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='subscriptions'
    )

    plan = models.ForeignKey(
        MembershipPlan,
        on_delete=models.PROTECT
    )

    start_date = models.DateField(
        default=timezone.localdate
    )

    end_date = models.DateField(blank=True)

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def save(self, *args, **kwargs):

        self.end_date = (
            self.start_date
            + timedelta(days=self.plan.duration_days)
        )

        super().save(*args, **kwargs)

    @property
    def is_active(self):
        return (
            self.start_date <= timezone.localdate()
            < self.end_date
        )

    def __str__(self):
        return f"{self.user.username} - {self.plan.name}"

class Attendance(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='attendance_records'
    )

    date = models.DateField(
        default=timezone.localdate
    )

    check_in_time = models.DateTimeField(
        default=timezone.now
    )

    class Meta:
        ordering = ['-check_in_time']

        constraints = [
            models.UniqueConstraint(
                fields=['user', 'date'],
                name='unique_daily_attendance'
            )
        ]

    def __str__(self):
        return f"{self.user.username} - {self.date}"

import uuid


class Payment(models.Model):

    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("success", "Success"),
        ("failed", "Failed"),
        ("cancelled", "Cancelled"),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="payments"
    )

    plan = models.ForeignKey(
        MembershipPlan,
        on_delete=models.PROTECT,
        related_name="payments"
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    transaction_id = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    completed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user.username} - {self.plan.name} - {self.status}"
