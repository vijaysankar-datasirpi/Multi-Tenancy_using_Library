from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('MT/',include('Students.urls')),
    path('MT/',include('Tenants.urls')),
]
