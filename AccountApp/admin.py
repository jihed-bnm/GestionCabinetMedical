from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from AppointmentApp.admin import AppointmentInline
from .models import Speciality, doctor, patient, user


# 3.1
@admin.register(Speciality)
class SpecialityAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)


# 3.2 + 3.6
@admin.register(doctor)
class doctorAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'licence_number', 'phone')
    list_filter = ('specialties',)
    search_fields = ('licence_number', 'last_name', 'first_name')
    ordering = ('last_name',)
    filter_horizontal = ('specialties',)
    fieldsets = (
        ('Compte', {'fields': ('username', 'first_name', 'last_name', 'email')}),
        ('Médecin', {'fields': ('licence_number', 'phone', 'specialties')}),
    )

    # identifiant metier non modifiable apres la creation
    def get_readonly_fields(self, request, obj=None):
        return ('licence_number',) if obj else ()


# 3.3 + 3.5 + 3.6
@admin.register(patient)
class patientAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'national_id', 'phone', 'birth_date')
    search_fields = ('last_name', 'first_name', 'national_id')
    ordering = ('last_name',)
    fieldsets = (
        ('Compte', {'fields': ('username', 'first_name', 'last_name', 'email')}),
        ('Patient', {'fields': ('national_id', 'phone', 'birth_date')}),
    )
    inlines = [AppointmentInline]

    def get_readonly_fields(self, request, obj=None):
        return ('national_id',) if obj else ()


# 3.4 : mot de passe toujours hache
@admin.register(user)
class CustomUserAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations personnelles', {'fields': ('first_name', 'last_name', 'email')}),
    )
