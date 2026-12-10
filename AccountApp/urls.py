from django.urls import path

from AccountApp.views import DoctorDetailView, ListDoctorView, homePage, listDoctors

urlpatterns = [
    path('home/<str:name>/', homePage, name='home'),
    path('listDoctors/', ListDoctorView.as_view(), name='listDoctors'),
    path('listDoctorsFct/', listDoctors, name='listDoctorsFct'),
    path('doctor/<int:pk>/', DoctorDetailView.as_view(), name='doctorDetail'),
]
