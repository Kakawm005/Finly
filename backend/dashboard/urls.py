from django.urls import path
from .views import DashboardView

urlpatterns = [
    path('dashboard/<int:pk>/', DashboardView.as_view(), name='dashboardview'),
]
