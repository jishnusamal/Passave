from django.http import HttpResponse
from django.template.loader import render_to_string
from Passave.models import Passave

def home(request, *args, **kwargs):
    obj = Passave.objects.all().first()
    queryset = Passave.objects.all()
    context = {
        'Head' : 'Passave - The Password Safe',
        'object' : obj,
        'list' : queryset,
        'title' : obj.website_name,
        'url' : obj.website,
        'username' : obj.username,
        'password' : obj.password
    }

    return HttpResponse(render_to_string('home.html', context=context))


