from django.contrib import admin
from django.urls import path
from .views import home
from accounts.views import (
    login,
    logout,
    register,
)
from Passave.views import (
    password_view,
)

urlpatterns = [
    path('', home),
    path('admin/', admin.site.urls),
    path('accounts/login/', login),
    path('logout/', logout),
    path('accounts/register/', register),
    path('user/passwords/', password_view)
]
