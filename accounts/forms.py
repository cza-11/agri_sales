from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import User


class UserRegisterForm(UserCreationForm):
    phone = forms.CharField(max_length=11, required=False, label='手机号')
    address = forms.CharField(max_length=200, required=False, label='地址')

    class Meta:
        model = User
        fields = ['username', 'email', 'phone', 'address', 'password1', 'password2']


class UserUpdateForm(UserChangeForm):
    password = None
    phone = forms.CharField(max_length=11, required=False, label='手机号')
    address = forms.CharField(max_length=200, required=False, label='地址')

    class Meta:
        model = User
        fields = ['username', 'email', 'phone', 'address', 'avatar']
