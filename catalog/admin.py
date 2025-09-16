from django.contrib import admin

# Register your models here.
from . models import bank_model,bank_score,bank_details

# Register your models here.

admin.site.register(bank_model)
admin.site.register(bank_score)
admin.site.register(bank_details)