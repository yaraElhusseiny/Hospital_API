from django.db import models

# Create your models here.
# Code-First: each table is a class, Django ORM converts it to SQL.


class Patient(models.Model):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
    ]

    name = models.CharField(max_length=150)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=6, choices=GENDER_CHOICES)
    # The patient enters a phone number or an email (at least one of them)
    phone_number = models.CharField(max_length=15, unique=True, blank=True, null=True)
    email = models.EmailField(unique=True, blank=True, null=True)

    def __str__(self):
        return f"{self.name} - {self.phone_number or self.email}"


class Doctor(models.Model):
    name = models.CharField(max_length=100, unique=True)
    email = models.EmailField(unique=True)
    specialization = models.CharField(max_length=100)
    experience_years = models.PositiveIntegerField(help_text="Years of experience")

    def __str__(self):
        return f"{self.name} - {self.specialization}"


class Appointment(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Scheduled', 'Scheduled'),
        ('Completed', 'Completed'),
    ]

    # Appointment connects the patient with the doctor (m-m)
    # CASCADE: when a patient or a doctor is deleted, his appointments are deleted
    patient = models.ForeignKey(
        Patient, on_delete=models.CASCADE, related_name="appointments"
    )
    doctor = models.ForeignKey(
        Doctor, on_delete=models.CASCADE, related_name="appointments"
    )
    # Date and time of the visit, e.g. 2026-12-25T10:30:00
    appointment_date = models.DateTimeField()
    # Every new appointment starts as Pending
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Pending')

    class Meta:
        # A doctor cannot have two appointments at the same date and time
        constraints = [
            models.UniqueConstraint(
                fields=["doctor", "appointment_date"], name="unique_doctor_date"
            )
        ]

    def __str__(self):
        return f"{self.patient.name} with {self.doctor.name} at {self.appointment_date:%Y-%m-%d %H:%M} ({self.status})"
