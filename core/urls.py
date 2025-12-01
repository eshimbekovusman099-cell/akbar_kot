from django.contrib import admin
from django.urls import path, include
from tasks.views import home

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),       # Главная страница
    path('api/', include('tasks.urls')),  # API и Swagger
]
