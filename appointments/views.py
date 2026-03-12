from django.shortcuts import render
from .models import Appointment
from records.models import MedicalRecord

def home(request):

    appointments = Appointment.objects.all()
    records = MedicalRecord.objects.all()

    context = {
        "appointments": appointments,
        "records": records
    }

    return render(request, "home.html", context)