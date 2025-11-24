# geoapp/forms.py

from django import forms

# List of continents supported by the REST Countries API
CONTINENT_CHOICES = [
    ('Africa', 'Africa'),
    ('Americas', 'Americas'),
    ('Asia', 'Asia'),
    ('Europe', 'Europe'),
    ('Oceania', 'Oceania'),
]

class ContinentForm(forms.Form):
    """Form to select the continent."""
    continent = forms.ChoiceField(
        choices=CONTINENT_CHOICES,
        label="Select a Continent",
        widget=forms.Select(attrs={'class': 'form-control'}) # For Bootstrap styling
    )
