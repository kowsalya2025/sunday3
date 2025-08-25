from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Enrollment
from django.core.mail import send_mail

@receiver(post_save, sender=Enrollment)
def send_welcome_email(sender, instance, created, **kwargs):
    if created:
        send_mail(
            subject="Welcome to the Course!",
            message=f"Hi {instance.student.username}, you are now enrolled in {instance.course.title}.",
            from_email="admin@lms.com",
            recipient_list=[instance.student.email],
        )
