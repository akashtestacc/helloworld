from django.shortcuts import render
from django.http import HttpResponse
from .models import Newsletter

def home(request):
    return render(request, 'index.html')

def about(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        email = request.POST.get('email')

        # Save into database
        Newsletter.objects.create(
            name=name,
            email=email
        )

        return HttpResponse("Data Stored Successfully!")

    return render(request, 'about.html')
def contact(request):
    return render(request,'contact.html')

