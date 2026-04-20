from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('projects/', include('projects.urls')),
    path('tasks/', include('tasks.urls')),
    # Корень редиректит на дашборд; сам /dashboard/ объявлен внутри tasks.urls
    path('', RedirectView.as_view(url='/tasks/dashboard/', permanent=False)),
]
