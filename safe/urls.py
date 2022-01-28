from django.urls import path
from .views import (
    view_passwords,
)

app_name = 'safe'

urlpatterns = [
    path('view/', view_passwords, name='view_passwords')
]