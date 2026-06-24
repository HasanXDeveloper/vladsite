from django.contrib import admin
from django.urls import path, include # Обязательно добавь include

urlpatterns = [
    path('admin/', admin.site.view_urls if hasattr(admin.site, 'view_urls') else admin.site.urls),
    path('', include('main.urls')), # Этой строкой мы подключаем файл из папки main
]