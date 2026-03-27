from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import UserCreationForm
from django.http import JsonResponse
from django.contrib.auth.models import User

def home(request):
    # 示例2：渲染HTML模板（需先创建templates文件夹）
    return render(request, 'home.html')  # 假设模板文件存在
def user_login(request):
    if request.method == 'POST':
        # 处理登录逻辑（示例）
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')  # 登录成功后跳转首页
        else:
            # 登录失败处理
            return render(request, 'login.html', {'error': '用户名或密码错误'})
    else:
        # 显示登录表单
        return render(request, 'login.html')
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()  # 保存新用户
            login(request, user)  # 注册后自动登录
            return redirect('home')  # 跳转首页
    else:
        form = UserCreationForm()  # 显示空表单
    return render(request, 'register.html', {'form': form})
def check_username(request):
    if request.method == 'GET':
        username = request.GET.get('username', '')
        # 检查用户名是否已存在
        exists = User.objects.filter(username=username).exists()
        return JsonResponse({'exists': exists})  # 返回JSON结果

