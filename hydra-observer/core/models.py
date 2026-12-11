from django.db import models

# Create your models here.

class Application(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at= models.DateTimeField(auto_now=True)

class ApplicationConfig(models.Model):

    application = models.OneToOneField(
        Application,
        on_delete=models.CASCADE,
        related_name="config"
    )

    docker_container_name = models.CharField(max_length=200)
    prometheus_url = models.URLField()
    
    updated_at = models.DateTimeField(auto_now=True)



    
