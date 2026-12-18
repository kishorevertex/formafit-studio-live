from django.conf import settings
from django.core.mail import send_mail
from django.shortcuts import render
from django.shortcuts import redirect
from django.contrib import messages
from .forms import ContactForm


def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def programs(request):
    return render(request, 'programs.html')


def contact(request):

    if request.method == 'POST':
        form = ContactForm(request.POST)

        if form.is_valid():

            contact_message = form.save()

            subject = f"FormaFit Contact: {contact_message.subject}"

            email_message = (
                f"New message from FormaFit Studio\n\n"
                f"Name: {contact_message.name}\n"
                f"Email: {contact_message.email}\n"
                f"Subject: {contact_message.subject}\n\n"
                f"Message:\n{contact_message.message}"
            )

            try:
                send_mail(
                    subject=subject,
                    message=email_message,
                    from_email=settings.MAILERS["default"]["OPTIONS"]["username"],
                    recipient_list=[settings.CONTACT_NOTIFICATION_EMAIL],
                    fail_silently=False,
                )

                messages.success(
                    request,
                    "Your message has been sent successfully!"
                )

            except Exception:
                messages.warning(
                    request,
                    "Your message was saved, but email delivery failed."
                )

            return redirect('contact')

    else:
        form = ContactForm()

    return render(request, 'contact.html', {
        'form': form
    })


def welcome_view(request):
    return render(request, "core/welcome.html")



