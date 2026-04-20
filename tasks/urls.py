from django.urls import path
from .views import DashboardView, TaskListView

app_name = 'tasks'

urlpatterns = [
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
    path('', TaskListView.as_view(), name='list'),
]
