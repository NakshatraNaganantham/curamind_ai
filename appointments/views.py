from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to Curamind AI Hospital System")