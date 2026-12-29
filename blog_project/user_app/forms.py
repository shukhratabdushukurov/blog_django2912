from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User


class LoginForm(AuthenticationForm):
    username = forms.CharField(label='Адрес эл. почты или имя пользователя', widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Введите свой адрес эл.почты или имя пользователя',
    }))
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Введите свой пароль',
    }))

    class Meta:
        model = User


class RegistrationForm(UserCreationForm):
    email = forms.EmailField(label='Адрес эл. почты', widget=forms.EmailInput(attrs={
        'class': 'form-control',
        'placeholder': 'Введите свой адрес эл.почты',
    }))
    username = forms.CharField(label='Имя пользователя', widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Введите свое имя пользователя',
    }))
    password1 = forms.CharField(label='Пароль', widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Введите свой пароль',
    }))
    password2 = forms.CharField(label='Подтверждение пароля', widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Подтвердите введенный пароль',
    }))

    class Meta:
        model = User
        fields = ('email', 'username', 'password1', 'password2')
