from core.models import ContactMessage

contact_data = [
    (
        "Arun Kumar",
        "arun.demo@example.com",
        "Membership Enquiry",
        "I would like to know more about the Basic membership plan."
    ),
    (
        "Priya S",
        "priya.demo@example.com",
        "Personal Training",
        "Do you provide personal training for beginners?"
    ),
    (
        "Rahul R",
        "rahul.demo@example.com",
        "Gym Timings",
        "Please share the gym opening and closing timings."
    ),
    (
        "Meena R",
        "meena.demo@example.com",
        "Weight Loss Program",
        "I am interested in joining a beginner weight loss program."
    ),
    (
        "Vikram S",
        "vikram.demo@example.com",
        "Premium Membership",
        "What benefits are included in the Premium membership?"
    ),
]

created_count = 0

for name, email, subject, message in contact_data:

    contact, created = ContactMessage.objects.get_or_create(
        email=email,
        subject=subject,
        defaults={
            "name": name,
            "message": message,
        }
    )

    if created:
        created_count += 1

print("--------------------------------")
print("New contact enquiries:", created_count)
print("Total contact enquiries:", ContactMessage.objects.count())
