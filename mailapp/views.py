from django.core.mail import send_mail
from django.http import HttpResponse
from django.conf import settings

def simple_email(request):
    send_mail(
        "Test Subject",
        "This is a test email from Django.",
        settings.EMAIL_HOST_USER,   # 
        ["pavanid407@gmail.com"],    # put your test email
        fail_silently=False,
    )
    return HttpResponse("Email Sent Successfully")
