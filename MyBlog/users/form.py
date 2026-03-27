from django import forms
from django.contrib.auth import get_user, get_user_model
from django.contrib.auth.forms import UserCreationForm, PasswordChangeForm


class UserRegisterForm(UserCreationForm):
    username = forms.CharField(max_length=30, label='Имя пользователя')
    password1 = forms.CharField(max_length=50, label='Пароль', widget=forms.PasswordInput())
    password2 = forms.CharField(max_length=50, label='Повтор пароля', widget=forms.PasswordInput())

    class Meta:
        model = get_user_model()
        fields = ['username', 'email', 'first_name', 'last_name', 'password1', 'password2']
        labels = {
            'email': 'E-mail',
            'first_name': 'Имя',
            'last_name': 'Фамилия',
        }
        widget = {

        }


class ProfileUserForm(forms.ModelForm):
    username = forms.CharField(disabled=True, max_length=30, label='Имя пользователя')
    email = forms.CharField(disabled=True, max_length=50, label='E-mail')

    class Meta:
        model = get_user_model()
        fields = ['username', 'email', 'first_name', 'last_name']
        labels = {
            'first_name': 'Имя',
            'last_name': 'Фамилия',
        }
        widget = {
            'first_name': forms.TextInput(attrs={'class': 'form-input'}),
            'last_name': forms.TextInput(attrs={'class': 'form-input'}),
        }

class UserPasswordChangeForm(PasswordChangeForm):
    old_password = forms.CharField(label='', widget=forms.PasswordInput())
    new_password1 = forms.CharField(label='', widget=forms.PasswordInput())
    new_password2 = forms.CharField(label='', widget=forms.PasswordInput())