
from django.contrib.auth import get_user_model
from django.utils import timezone

from memberships.models import MembershipPlan, MemberSubscription

User = get_user_model()

assignments = [
    ("arun_fit", "Basic"),
    ("priya_fit", "Standard"),
    ("rahul_fit", "Premium"),
]

today = timezone.localdate()

for username, plan_name in assignments:

    user = User.objects.get(username=username)

    plan = MembershipPlan.objects.get(name=plan_name)

    existing = MemberSubscription.objects.filter(
        user=user,
        start_date__lte=today,
        end_date__gt=today
    ).exists()

    if existing:
        print(username, "- Already has an active membership")

    else:
        MemberSubscription.objects.create(
            user=user,
            plan=plan
        )

        print(username, "-", plan_name, "- Subscription created")

print("--------------------------------")
print("Total subscriptions:", MemberSubscription.objects.count())
