"""URL configuration for the MedSurvey project."""
from django.contrib import admin
from django.urls import path

import LoginAndRegister.views as LoginAndRegister
import Tester.views as Tester
from DocPage.views import DocPage, UserEdit, ValListPage

urlpatterns = [
    path('admin/', admin.site.urls),
    path('test', Tester.test, name='test'),
    path('login/', LoginAndRegister.LoginPage, name='login'),
    path('logout', LoginAndRegister.logoutPage, name='logout'),
    path('', LoginAndRegister.MainPage, name='main'),
    path('register', LoginAndRegister.RegisterPage, name='register'),
    path('doctor', DocPage, name='doctor'),
    path('UserEdit', UserEdit, name='UserEdit'),
    path('ValListPage', ValListPage, name='ValListPage'),
    path('scan', LoginAndRegister.scan_page, name='scan_page'),
]
