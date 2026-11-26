from django.db import models


class status(models.TextChoices):
    PENDING = 'Pending', 'Pending'
    CONFIRMED = 'Confirmed', 'Confirmed'
    CANCELLED = 'Cancelled', 'Cancelled'


class Appointment(models.Model):
    reason = models.TextField()
    duration_minutes = models.DurationField()
    appointment_date = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    status = models.CharField(max_length=10, choices=status.choices, default=status.PENDING)

    doctor = models.ForeignKey('AccountApp.Doctor', on_delete=models.CASCADE, null=True, blank=True)
    patient = models.ForeignKey('AccountApp.Patient', on_delete=models.CASCADE, null=True, blank=True)
