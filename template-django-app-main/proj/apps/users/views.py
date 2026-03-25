from django.shortcuts import render, redirect
from .forms import CustomUserCreationForm
from django.contrib.auth import login
from django.contrib import messages

# Create your views here.


def test_main(request):
    return render(request,"pages/users-page.html",{'text':'hello world!'})



def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()  # сохраняем нового пользователя
            login(request, user)  # сразу логиним
            messages.success(request, 'Регистрация прошла успешно!')
            return redirect('home')  # перенаправляем на главную
    else:
        form = CustomUserCreationForm()
    return render(request, 'users/register.html', {'form': form})




from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, authenticate

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.info(request, f'Добро пожаловать, {username}!')
                return redirect('home')
            else:
                messages.error(request, 'Неверное имя пользователя или пароль')
        else:
            messages.error(request, 'Ошибка в форме')
    else:
        form = AuthenticationForm()
    return render(request, 'users/login.html', {'form': form})



from django.contrib.auth import logout
from django.shortcuts import redirect

def user_logout(request):
    logout(request)
    messages.info(request, 'Вы вышли из системы.')
    return redirect('home')