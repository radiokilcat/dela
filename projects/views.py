from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView


class ProjectListView(LoginRequiredMixin, TemplateView):
    template_name = 'projects/list.html'
