from django.db import models

# Create your models here.
class Settings(models.Model):
    title = models.CharField(max_length=45, verbose_name="Title")
    description = models.TextField(verbose_name="Description")
    class Meta:
        verbose_name = "Settings"
        verbose_name_plural = "Settings"