from django.contrib import admin
from .models import TestModel

# Register your models here.
@admin.register(TestModel)
class AdminTest(admin.ModelAdmin):
    list_display = ('name',)