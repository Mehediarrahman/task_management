
from django.contrib import admin
from django.urls import path
from Task_Manager.views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',homePage,name="homePage"),
    path('signup/',signupPage,name="signupPage"),
    path('login/',loginPage,name="loginPage"),
    path('loginout/',logoutPage,name="logoutPage"),
    path('dashboard/',dashboardPage,name="dashboardPage"),
    path('taskPage/',taskPage,name="taskPage"),
    path('taskEditPage/<int:id>',taskEditPage,name="taskEditPage"),
    path('taskPageDelete/<int:id>',taskDeletePage,name="taskDeletePage"),

    
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
