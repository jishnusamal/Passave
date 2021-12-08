from django.contrib.auth.password_validation import password_changed
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = request.POST['username']
            password = request.POST['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('/passwords/save')
    else:
        form = AuthenticationForm(request)
    context = { 
        'error': 'Could not log you in.',
        "form": form,
    }
    return render(request, "accounts/login.html", context)

def logout_view(request):
    if request.method == "POST":
        logout(request)
        return redirect('/')
    return render(request, "accounts/logout.html", {})

def register_view(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        #user_obj = form.save()
        return redirect('/account/login')
    context = {"form": form}
    return render(request, 'accounts/register.html', context)
    
