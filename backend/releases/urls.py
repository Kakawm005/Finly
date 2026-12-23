from django.urls import path
from .views import ReleasesView, ReleaseDetailView

urlpatterns = [
    path('releases/<int:pk>/', ReleasesView.as_view(), name='releasesview'),
    path('transactions/<int:pk>/', ReleaseDetailView.as_view(), name='transaction-detail'),
]
