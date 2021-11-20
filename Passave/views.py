from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Passave
from .forms import PassaveForm

@login_required
def password_view(request):
    obj = Passave.objects.all().first()
    queryset = Passave.objects.all()
    context = {
        'head': 'Passave - The Password Safe',
        'object' : obj,
        'list' : queryset,
        'title' : obj.website_name,
        'url' : obj.website,
        'username' : obj.username,
        'password' : obj.password,
    }
    return render(request, 'Passave/password_view.html', context)

@login_required
def password_save_view(request):
    form = PassaveForm(request.POST or None)
    if form.is_valid():
        obj = form.save(commit=False)
        obj.save()
        return redirect('/passwords/')
    context ={
        'form': form
    }
    return render(request, 'Passave/password-save.html', context)