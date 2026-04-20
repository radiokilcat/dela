from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView, View
from django.urls import reverse_lazy
from django.shortcuts import redirect

from .forms import RegisterForm, LoginForm


class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy('tasks:dashboard')

    def dispatch(self, request, *args, **kwargs):
        # Авторизованного пользователя сразу на дашборд
        if request.user.is_authenticated:
            return redirect('tasks:dashboard')
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return redirect(self.success_url)


class UserLoginView(LoginView):
    form_class = LoginForm
    template_name = 'accounts/login.html'

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('tasks:dashboard')
        return super().dispatch(request, *args, **kwargs)


class LogoutView(LoginRequiredMixin, View):
    def post(self, request):
        logout(request)
        return redirect('accounts:login')
