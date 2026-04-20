from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'tasks/dashboard.html'


class TaskListView(LoginRequiredMixin, TemplateView):
    template_name = 'tasks/list.html'
