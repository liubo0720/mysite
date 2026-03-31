from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User  # 内置用户模型
from .forms import RegisterForm
from django.http import JsonResponse

def home(request):  # 必须有这个函数
    return render(request, 'home.html')  # 或其他响应逻辑

def user_login(request):
    if request.method == 'POST':
        # 获取表单数据
        username = request.POST.get('username')
        password = request.POST.get('password')
        # 验证用户
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)  # 登录用户
            return redirect('home')  # 登录成功后跳转到首页
        else:
            return render(request, 'login.html', {'error': '用户名或密码错误'})
    # GET请求时返回登录页面
    return render(request, 'login.html')

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            # 获取表单数据
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            email = form.cleaned_data['email']
            # 创建用户（Django自动加密密码）
            User.objects.create_user(
                username=username,
                password=password,
                email=email
            )
            return redirect('login')  # 注册成功后跳转到登录页
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})
def check_username(request):
    username = request.GET.get('username', '')
    exists = User.objects.filter(username=username).exists()
    return JsonResponse({'exists': exists})




