from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import render, redirect
from django.contrib.auth.models import User

from .forms import CustomUserCreationForm
from .models import InvitationCode


def is_user_in_group(user, group_name):
    return user.groups.filter(name=group_name).exists()

def MainPage(request):
    if request.user.is_authenticated:
        if is_user_in_group(request.user, 'Doctors'):
            return redirect("doctor")
        else:
            return redirect('test')
    else:
        return redirect('login')

def logoutPage(request):
    logout(request)
    return redirect('login')
def LoginPage(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)  # Сохраняем пользователя в сессии
                if is_user_in_group(request.user, 'Doctors'):
                    return redirect('doctor')
                return redirect('test')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def RegisterPage(request):
    # id = request.GET.get('id', "0")
    # if InvitationCode.objects.filter(code=id).exists():
    if request.method == 'POST' and "code" in request.POST.keys():
        code = request.POST.get('code')
        if not InvitationCode.objects.filter(code=code).exists() or InvitationCode.objects.get(code=code).is_used:
                return redirect('login')
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Автоматически войти после регистрации
            InvCode = InvitationCode.objects.get(code=code)
            InvCode.used_by_id = user.id
            InvCode.is_used = True
            InvCode.save()
            return redirect('test')
    else:
        return redirect('login')
    return render(request, 'register.html', {'form': form, "code":code})
    # else: return redirect('login')

def scan_page(request):
    return render(request, 'scan.html')