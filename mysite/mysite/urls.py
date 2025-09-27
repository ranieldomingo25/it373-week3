from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to my Django site!")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),
    path('announcements/', include('announcements.urls')),  # 👈 include app urls
]
