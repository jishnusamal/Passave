from django import forms
from django.forms import fields
from .models import Passave

class PassaveForm(forms.ModelForm):
    class Meta:
        model = Passave
        fields = ['website_name', 'website', 'username', 'password']

    