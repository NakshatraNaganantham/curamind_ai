from django.http import JsonResponse

def ai_test(request):
    result = {
        "patient": "Test Patient",
        "risk": "High",
        "suggestion": "Immediate doctor consultation required"
    }
    return JsonResponse(result)