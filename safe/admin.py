from django.contrib import admin
from .models import Passave


class PassaveAdmin(admin.ModelAdmin):
    list_display = ["user", "website_name", "website"]
    raw_id_fields = [
        "user",
    ]


admin.site.register(Passave, PassaveAdmin)
