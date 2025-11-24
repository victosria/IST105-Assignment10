# geoapp/views.py

from django.shortcuts import render, redirect
from django.urls import reverse
from django.http import HttpResponse
from django.conf import settings
import requests
import os
import random
from dotenv import load_dotenv

from .forms import ContinentForm
from .models import WeatherSearch

# Load environment variables from .env file
load_dotenv()
OPENWEATHERMAP_API_KEY = os.getenv("OPENWEATHERMAP_API_KEY")

# --- API CONFIGURATION ---
REST_COUNTRIES_URL = "https://restcountries.com/v3.1/region/{continent}"
OPENWEATHERMAP_URL = "https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"


def continent_selection(request):
    """
    Renders the form to select a continent.
    """
    form = ContinentForm()
    # The history link is needed on the form page
    history_url = reverse('search_history')
    return render(request, 'continent_form.html', {'form': form, 'history_url': history_url})


def search_results(request):
    """
    Handles the form submission, fetches data from APIs, and saves results to MongoDB.
    """
    if request.method == 'POST':
        form = ContinentForm(request.POST)

        if form.is_valid():
            continent = form.cleaned_data['continent']
            final_results = []
            error_message = None

            # 1. Fetch countries from REST Countries API
            try:
                url = REST_COUNTRIES_URL.format(continent=continent)
                response = requests.get(url, timeout=10)
                response.raise_for_status() # Raise HTTPError for bad responses (4xx or 5xx)
                countries_data = response.json()
            except requests.exceptions.RequestException as e:
                error_message = f"Error fetching countries for {continent}: {e}"
                return render(request, 'search_results.html', {'error_message': error_message})

            # Filter countries that have a capital city listed
            countries_with_capitals = [
                c for c in countries_data 
                if 'capital' in c and c['capital'] and c['capital'][0] is not None
            ]

            # 2. Select 5 random countries
            # Ensure we have at least 5 countries, otherwise select all available
            num_countries = min(5, len(countries_with_capitals))
            selected_countries = random.sample(countries_with_capitals, num_countries)

            # 3. Fetch weather for each selected country
            for country in selected_countries:
                country_name = country['name']['common']
                # The capital field is usually a list, take the first element
                capital_city = country['capital'][0] 

                weather_url = OPENWEATHERMAP_URL.format(
                    city=capital_city,
                    api_key=OPENWEATHERMAP_API_KEY
                )

                try:
                    weather_response = requests.get(weather_url, timeout=5)
                    weather_response.raise_for_status()
                    weather_data = weather_response.json()

                    # Extract necessary data
                    temp = weather_data.get('main', {}).get('temp')
                    description = weather_data.get('weather', [{}])[0].get('description')

                    final_results.append({
                        'country': country_name,
                        'capital': capital_city,
                        'temperature': f"{temp}°C" if temp is not None else "N/A",
                        'description': description if description is not None else "N/A"
                    })
                except requests.exceptions.HTTPError:
                    # Skip if OpenWeatherMap API returns a 404/city not found error
                    final_results.append({
                        'country': country_name,
                        'capital': capital_city,
                        'temperature': "N/A",
                        'description': "City not found or API error."
                    })
                except requests.exceptions.RequestException as e:
                    # Log or handle other request errors
                    print(f"Error fetching weather for {capital_city}: {e}")
                    final_results.append({
                        'country': country_name,
                        'capital': capital_city,
                        'temperature': "N/A",
                        'description': "Network error."
                    })

            # 4. Save results to MongoDB
            if final_results:
                WeatherSearch.objects.create(
                    continent=continent,
                    results=final_results
                )

            return render(request, 'search_results.html', {
                'continent': continent,
                'results': final_results,
                'history_url': reverse('search_history'),
                'new_search_url': reverse('continent_selection')
            })

    # If not POST, redirect to the selection form
    return redirect('continent_selection')


def search_history(request):
    """
    Retrieves and displays the historical search results from MongoDB.
    """
    # Fetch all records, ordered by timestamp descending (most recent first)
    history = WeatherSearch.objects.all().order_by('-timestamp')

    return render(request, 'history.html', {
        'history': history,
        'new_search_url': reverse('continent_selection')
    })
