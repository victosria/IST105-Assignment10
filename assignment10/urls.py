"""
URL configuration for assignment10 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
# assignment10/urls.py
from django.contrib import admin
from django.urls import path, include  # <-- IMPORTANTE: Adicione 'include'

urlpatterns = [
    path('admin/', admin.site.urls),
    # Adicione a rota principal para a aplicação geoapp
    path('geo/', include('geoapp.urls')),
]
