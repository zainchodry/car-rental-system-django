from django.urls import path
from . views import *
from . forms import LoginForm
from django.contrib.auth import views as auth_views



urlpatterns = [
    path('', Register, name = 'register'),
    path('accounts/login/', auth_views.LoginView.as_view(template_name = 'login.html', authentication_form = LoginForm), name = 'login'),
    path('logout', logout, name = 'logout')
    
]
