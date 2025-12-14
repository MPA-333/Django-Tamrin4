from django.urls import path
from app.workshop.views import WorkshopInformationView


urlpatterns = [
    path("information/", WorkshopInformationView.as_view(), name="information"),
]