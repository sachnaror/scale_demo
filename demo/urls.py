from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),

    path("api/no-pagination/", views.api_no_pagination),
    path("api/pagination/", views.api_pagination),
    path("api/search/", views.api_search),
    path("api/bulk-delete/", views.api_bulk_delete),

    path("api/performance/", views.api_performance),
    path("api/seed/", views.api_seed_dataset),
    path("api/dataset-status/", views.api_dataset_status),
]
