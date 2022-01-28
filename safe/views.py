from django.shortcuts import render
from .models import Passave

def view_passwords(request, user=None):
    obj = Passave.objects.all().first()
    qs = Passave.objects.all()
    
    context = {
        'obj': obj,
        'qs': qs,
    }
    
    return render(request, 'safe/view-passwords.html', context)

def save_passwords(request):
    context = {
    }
    return render(request, 'safe/safe-passwords.html', context)
