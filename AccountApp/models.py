from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, RegexValidator
from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone


# ---- Controle de saisie : validators reutilisables ----
def validate_past_date(value):
    """birth_date doit etre anterieure a la date du jour (methode 1 : validator)."""
    if value >= timezone.localdate():
        raise ValidationError("La date de naissance doit être antérieure à aujourd'hui.")


eight_digits_validator = RegexValidator(
    r'^\d{8}$', "Ce champ doit contenir exactement 8 chiffres."
)


class user(AbstractUser):
    pass


class Speciality(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class doctor(user):
    licence_number = models.CharField(
        max_length=6, unique=True, validators=[MinLengthValidator(6)]
    )
    phone = models.CharField(max_length=8, validators=[eight_digits_validator])
    specialties = models.ManyToManyField('Speciality', related_name='doctors', blank=True)


class patient(user):
    national_id = models.CharField(
        max_length=8, unique=True, validators=[eight_digits_validator]
    )
    phone = models.CharField(max_length=8, validators=[eight_digits_validator])
    birth_date = models.DateField(validators=[validate_past_date])
