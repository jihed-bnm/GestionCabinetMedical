from datetime import timedelta

from django.contrib import admin
from django.utils import timezone

from .models import Appointment, status


# 4.3 : filtre personnalise selon la date du rendez-vous
class DateRangeFilter(admin.SimpleListFilter):
    title = 'date du rendez-vous'
    parameter_name = 'periode'

    def lookups(self, request, model_admin):
        return [
            ('today', "Aujourd'hui"),
            ('week', 'Cette semaine'),
            ('upcoming', 'À venir'),
        ]

    def queryset(self, request, queryset):
        today = timezone.localdate()
        if self.value() == 'today':
            return queryset.filter(appointment_date__date=today)
        if self.value() == 'week':
            start = today - timedelta(days=today.weekday())   # lundi
            end = start + timedelta(days=6)                    # dimanche
            return queryset.filter(appointment_date__date__range=(start, end))
        if self.value() == 'upcoming':
            return queryset.filter(appointment_date__gt=timezone.now())
        return queryset


# 3.5 : historique des rendez-vous dans la fiche du patient (importe dans AccountApp/admin.py)
class AppointmentInline(admin.StackedInline):
    model = Appointment
    fk_name = 'patient'
    extra = 0
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    # 4.2
    list_display = ('appointment_date', 'doctor', 'patient', 'duration_minutes', 'status')
    # 4.3
    list_filter = ('status', 'doctor', DateRangeFilter)
    # 4.4
    search_fields = ('patient__last_name', 'patient__national_id',
                     'doctor__last_name', 'doctor__licence_number')
    # 4.5
    ordering = ('-appointment_date',)
    # 4.6
    readonly_fields = ('created_at', 'updated_at')
    # 4.7
    fieldsets = (
        ("Participants", {"fields": ("doctor", "patient")}),
        ("Planification", {"fields": ("appointment_date", "duration_minutes", "status")}),
        ("Dossier", {"fields": ("reason", "prescription")}),
        ("Suivi", {"fields": ("created_at", "updated_at")}),
    )
    # 4.8
    actions = ['confirmer_rdv', 'annuler_rdv']

    @admin.action(description="Confirmer les rendez-vous sélectionnés")
    def confirmer_rdv(self, request, queryset):
        n = queryset.update(status=status.CONFIRMED)
        self.message_user(request, f"{n} rendez-vous confirmé(s).")

    @admin.action(description="Annuler les rendez-vous sélectionnés")
    def annuler_rdv(self, request, queryset):
        n = queryset.update(status=status.CANCELLED)
        self.message_user(request, f"{n} rendez-vous annulé(s).")
