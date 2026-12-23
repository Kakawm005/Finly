from django.urls import path
from .views import CategoryView

urlpatterns = [
    path('<int:pk>/', CategoryView.as_view(), name='categoryview'),
]
