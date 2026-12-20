"""
BONUS: Django Signals

A signal lets some code run automatically when an action happens
(for example: after an object is saved) without calling it from the view.

    sender   -> the model that sends the signal
    receiver -> the function that runs when the signal is sent
    post_save -> sent after .save()   (created=True when it is a new row)

The receivers are connected in apps.py -> ready()
"""
from django.conf import settings
from django.core.mail import send_mail
from django.db.models.signals import post_save
from django.dispatch import receiver

from rest_framework.authtoken.models import Token

from .models import Appointment


# Signal 1: create a token automatically for every new user
# (no need to create it from the admin page)
@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_auth_token(sender, instance=None, created=False, **kwargs):
    if created:
        Token.objects.create(user=instance)


# Signal 2: when a new appointment is booked -> send an email to the doctor
# and to the patient (if the patient has an email)
@receiver(post_save, sender=Appointment)
def appointment_booked(sender, instance, created, **kwargs):
    if created:
        date = instance.appointment_date.strftime('%Y-%m-%d %H:%M')

        recipients = [instance.doctor.email]
        if instance.patient.email:
            recipients.append(instance.patient.email)

        send_mail(
            subject='New appointment booked',
            message=(
                f'Patient: {instance.patient.name}\n'
                f'Doctor: {instance.doctor.name}\n'
                f'Date: {date}\n'
                f'Status: {instance.status}'
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=recipients,
        )


# Signal 3: when the appointment becomes Completed -> send an email to the patient
@receiver(post_save, sender=Appointment)
def appointment_completed(sender, instance, created, **kwargs):
    if not created and instance.status == 'Completed' and instance.patient.email:
        send_mail(
            subject='Your appointment is completed',
            message=(
                f'Dear {instance.patient.name},\n'
                f'Your appointment with {instance.doctor.name} is completed. Get well soon.'
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[instance.patient.email],
        )
