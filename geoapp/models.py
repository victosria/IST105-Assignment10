# geoapp/models.py

from djongo import models

class WeatherSearch(models.Model):
    """
    Model to store the historical weather search results in MongoDB.
    """
    continent = models.CharField(max_length=50)
    timestamp = models.DateTimeField(auto_now_add=True)
    # JSONField is ideal for storing the entire list of country results
    results = models.JSONField() 

    def __str__(self):
        return f"Search for {self.continent} at {self.timestamp.strftime('%Y-%m-%d %H:%M:%S')}"

    class Meta:
        # Explicitly define the collection name in MongoDB
        db_table = 'weather_searches'
