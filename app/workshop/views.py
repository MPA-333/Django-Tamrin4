from app.workshop.models import Workshop
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.conf import settings


# -----------------------------------------------------------------------
class WorkshopInformationView(ListView):
    model = Workshop
    template_name = "workshop/informations.html"
    context_object_name = "workshops"
    paginate_by = 3

    def get_queryset(self):
        query = super().get_queryset().filter(isActive=True)
        return query

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["load_media"] = settings.MEDIA_URL
        return context


# -----------------------------------------------------------------------


class WorkshopInformationDetailView(DetailView):
    model = Workshop
    template_name = "workshop/informations_detail.html"
    context_object_name = "item"

    def get_object(self, queryset = None):
        obj = super().get_object(queryset)
        obj.seen += 1
        obj.save(update_fields=["seen"])
        return obj

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["load_media"] = settings.MEDIA_URL
        return context
