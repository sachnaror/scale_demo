from django.db import models

class Investor(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)

class PerformanceLog(models.Model):
    action_type = models.CharField(max_length=50)
    description = models.TextField()
    rows_affected = models.IntegerField()
    server_time = models.FloatField()
    client_time = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

class DatasetState(models.Model):
    active_size = models.IntegerField(default=300)
    updated_at = models.DateTimeField(auto_now=True)


