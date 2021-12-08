from django.contrib import admin
from django.urls import path, include
from .views import home

urlpatterns = [
    path("", home),
    path("admin/", admin.site.urls),
    path("account/", include("accounts.urls")),
    path("passwords/", include("Passave.urls")),
]
