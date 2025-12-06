from django.urls import path
from .views import OverviewData

urlpatterns = [
    path("overview/data/",OverviewData.as_view()),
]
