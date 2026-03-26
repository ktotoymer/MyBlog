from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth.views import LoginView, LogoutView
from django.views.generic import CreateView


# Create your views here.
class LoginUser(LoginView):
    form_class = AuthenticationForm
    template_name = 'users/login.html'
    success_url = 'blog:homepage'
    extra_context = {
        'title': 'Авторизация',
    }


class RegisterUser(CreateView):
    model = User
    form_class = UserCreationForm
    template_name = 'users/register.html'
    success_url = 'blog:homepage'
    extra_context = {
        'title': 'Регистрация',
    }



class LogoutUser(LogoutView):
    template_name = 'blog/index.html'
    next_page = reverse_lazy('homepage')