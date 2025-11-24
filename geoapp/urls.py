# geoapp/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # Main route: http://<PUBLIC_IP>:8000/geo/
    path('', views.continent_selection, name='continent_selection'),
    # Route for results: http://<PUBLIC_IP>:8000/geo/search/
    path('search/', views.search_results, name='search_results'),
    # Route for history: http://<PUBLIC_IP>:8000/geo/history/
    path('history/', views.search_history, name='search_history'),
]
