# account/urls.py
from django.urls import path
from django.http import HttpResponse
from django.contrib.auth import views as auth_views

from . import views # این خط رو مطمئن شو که درست باشه و views.py رو import کنه

app_name = 'account' # توصیه شده برای namespace کردن

urlpatterns = [
    # اگر میخوای /account/ هم یک صفحه داشته باشه:
    # path('', views.some_default_account_view, name='index'), 
    
    path('profile/', views.profile_view, name='profile'),
    path('register/',views.register,name='register'),
    path('test/', lambda request: HttpResponse('ACCOUNT WORKS')),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path(
        'logout/',
        auth_views.LogoutView.as_view(next_page='/account/login/'),
        name='logout'
    ),

    # سایر path ها مثل login, logout, signup
]
