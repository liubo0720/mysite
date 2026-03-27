from django import forms
from django.contrib.auth.models import User  # 内置用户模型

class RegisterForm(forms.Form):
    username = forms.CharField(
        label='用户名',
        max_length=150,
        widget=forms.TextInput(attrs={'placeholder': '请输入用户名'})
    )
    password = forms.CharField(
        label='密码',
        widget=forms.PasswordInput(attrs={'placeholder': '至少8位'}),
        min_length=8
    )
    confirm_password = forms.CharField(
        label='确认密码',
        widget=forms.PasswordInput(attrs={'placeholder': '再次输入密码'})
    )
    email = forms.EmailField(
        label='邮箱',
        widget=forms.EmailInput(attrs={'placeholder': '请输入邮箱'})
    )

    # 自定义验证：密码一致性
    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')
        if password != confirm_password:
            raise forms.ValidationError("两次密码输入不一致")
        return cleaned_data
