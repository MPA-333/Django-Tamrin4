from django.urls import path
from app.workshop.views import WorkshopInformationView, WorkshopInformationDetailView


urlpatterns = [
    path("information/", WorkshopInformationView.as_view(), name="information"),
    path("information/<int:pk>", WorkshopInformationDetailView.as_view(), name="information_detail"),
]