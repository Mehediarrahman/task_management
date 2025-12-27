from django.contrib import admin
from myApp.models import *

admin.site.register(CustomUserModel)
admin.site.register(TaskModel)

# Register your models here.
