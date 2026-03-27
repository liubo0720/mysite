from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # 根路径指向home视图
    path('login/', views.user_login, name='login'),  # 登录页面路由
    path('register/', views.register, name='register'),  # 注册页面路由
    path('check-username/', views.check_username, name='check_username'),

]
