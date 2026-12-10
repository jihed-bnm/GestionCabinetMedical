from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.db import models
from django.utils import timezone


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
    prescription = models.FileField(
        upload_to='prescriptions/',
        blank=True,
        validators=[FileExtensionValidator(['pdf'])],
    )

    doctor = models.ForeignKey('AccountApp.Doctor', on_delete=models.CASCADE, null=True, blank=True)
    patient = models.ForeignKey('AccountApp.Patient', on_delete=models.CASCADE, null=True, blank=True)

    class Meta:
        verbose_name = 'appointment'
        verbose_name_plural = 'appointments'
        ordering = ['appointment_date']
        constraints = [
            # un meme medecin ne peut pas avoir deux rendez-vous a la meme date
            models.UniqueConstraint(
                fields=['doctor', 'appointment_date'],
                name='unique_doctor_appointment_date',
            ),
        ]

    def __str__(self):
        # 4.1 : libelle lisible au lieu de "Appointment object (1)"
        return f"{self.patient} - {self.doctor} - {self.appointment_date:%d/%m/%Y %H:%M}"

    def clean(self):
        """appointment_date doit etre dans le futur, a la creation ou si la date change."""
        super().clean()
        if self.appointment_date:
            date_changed = True
            if self.pk:
                old = Appointment.objects.filter(pk=self.pk).values_list('appointment_date', flat=True).first()
                date_changed = old != self.appointment_date
            if date_changed and self.appointment_date <= timezone.now():
                raise ValidationError(
                    {'appointment_date': "La date du rendez-vous doit être postérieure à maintenant."}
                )
