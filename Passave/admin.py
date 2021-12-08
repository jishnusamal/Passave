from django.contrib import admin
from .models import Passave


class PassaveAdmin(admin.ModelAdmin):
    list_display = ["id", "website_name", "website", "username", "password"]
    search_fields = ["id", "website_name", "website"]


admin.site.register(Passave, PassaveAdmin)
