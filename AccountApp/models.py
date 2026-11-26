from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, RegexValidator
from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone

class user(AbstractUser):
    pass


class Speciality(models.Model):
    name = models.CharField(max_length=100)


class doctor(user):
    licence_number = models.CharField(max_length=6, unique=True)
    phone = models.CharField(max_length=8)
    specialties = models.ManyToManyField('Speciality', related_name='doctors', blank=True)


class patient(user):
    national_id = models.CharField(max_length=8, unique=True)
    phone = models.CharField(max_length=8)
    birth_date = models.DateField()
