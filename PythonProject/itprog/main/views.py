from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from .models import Product

# Главная страница с товарами
def index(request):
    items = Product.objects.all()
    return render(request, 'main/index.html', {'products': items})

# Страница продавца
def seller_page(request):
    return render(request, 'main/seller.html')

# Регистрация
def register(request):
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        pc = request.POST.get('password_confirm')
        if p == pc:
            user = User.objects.create_user(username=u, password=p)
            login(request, user)
            return redirect('home')
    return render(request, 'main/register.html')

# Вход
def login_view(request):
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        user = authenticate(request, username=u, password=p)
        if user is not None:
            login(request, user)
            return redirect('home')
    return render(request, 'main/login.html')

# Выход
def logout_view(request):
    logout(request)
    return redirect('home')
def about(request):
    return render(request, 'main/about.html')  # или просто 'about.html', в зависимости от того, где лежит шаблон