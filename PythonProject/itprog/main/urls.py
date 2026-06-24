from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('seller/', views.seller_page, name='seller_info'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('about/', views.about, name='about'), # <-- Добавляем вот эту строку
]