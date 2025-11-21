from django.hhtp import HhtpResponse

def hello(request):
    return HhtpResponse("Привет , Жасмин!")
