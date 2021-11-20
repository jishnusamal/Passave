from django.urls import path
from .views import (
    password_view,
    password_save_view
)

app_name = 'passave'

urlpatterns = [
    path('', password_view, name='passwords'),
    path('save/', password_save_view, name='save-password'),
]