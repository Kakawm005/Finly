from django.urls import path
from .views import DashboardView

urlpatterns = [
    path('<int:pk>/', DashboardView.as_view(), name='dashboardview'),
]
