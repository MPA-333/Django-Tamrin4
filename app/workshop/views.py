from app.workshop.models import Workshop
from django.views.generic.list import ListView


class WorkshopInformationView(ListView):
    model = Workshop
    template_name = "workshop/informations.html"
    paginate_by = 3

