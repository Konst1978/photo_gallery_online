from django import forms
from django.contrib.auth.models import User

class SignupForm(forms.Form):
    username = forms.CharField(max_length=150, label="Логин")
    password = forms.CharField(widget=forms.PasswordInput, label="Пароль")
    email = forms.EmailField(label="Email")
    full_name = forms.CharField(max_length=200, label="Полное имя")
    city = forms.CharField(max_length=120, label="Город", required=False)
    country = forms.CharField(max_length=120, label="Страна", required=False)
    nickname = forms.CharField(max_length=120, label="Никнейм")

    def clean_username(self):
        u = self.cleaned_data["username"]
        if User.objects.filter(username=u).exists():
            raise forms.ValidationError("Такой логин уже занят")
        return u
