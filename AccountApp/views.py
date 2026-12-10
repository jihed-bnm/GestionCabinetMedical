from django.http import HttpResponse
from django.shortcuts import render
from django.views.generic import DetailView, ListView

from AccountApp.models import doctor


# Create your views here.
def homePage(request, name):
    return HttpResponse(f"Hello, {name}!")


# Vue fonction (FBV)
def listDoctors(request):
    doctors = doctor.objects.all()
    return render(request, 'Account/listDoctors.html', {'doctors': doctors})


# Vue classe (CBV)
class ListDoctorView(ListView):
    model = doctor
    template_name = 'Account/listeDoctors.html'
    context_object_name = 'doctors'


class DoctorDetailView(DetailView):
    model = doctor
    template_name = 'Account/doctorDetail.html'
    context_object_name = 'doctor'
