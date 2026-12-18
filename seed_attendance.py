from datetime import timedelta

from django.contrib.auth import get_user_model
from django.utils import timezone

from memberships.models import Attendance

User = get_user_model()

members = [
    "arun_fit",
    "priya_fit",
    "rahul_fit",
]

today = timezone.localdate()

created_count = 0

for username in members:

    user = User.objects.get(username=username)

    for days_ago in range(5):

        attendance_date = today - timedelta(days=days_ago)

        attendance, created = Attendance.objects.get_or_create(
            user=user,
            date=attendance_date
        )

        if created:
            created_count += 1

    print(username, "- Attendance history checked")

print("--------------------------------")
print("New attendance records:", created_count)
print("Total attendance records:", Attendance.objects.count())
