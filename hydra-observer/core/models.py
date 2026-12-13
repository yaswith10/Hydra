from django.db import models

# Create your models here.

class Application(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at= models.DateTimeField(auto_now=True)

    # Config Details
    docker_container_name = models.CharField(max_length=200, blank=True, default="")
    prometheus_url = models.URLField(blank=True, null=True)



    
