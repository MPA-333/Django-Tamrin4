from django.urls import path
from app.introduction.views import (
    historyView,
    departmentView,
    museumView,
    gardenView,
    visit_wayView,
    date_rule_priceView,
)

urlpatterns = [
    path("history/", historyView, name="history"),
    path("department/", departmentView, name="department"),
    path("department/museum/", museumView, name="museum"),
    path("department/garden/", gardenView, name="garden"),
    path("visit-way/", visit_wayView, name="way"),
    path("program-rule/", date_rule_priceView, name="pr"),
]
