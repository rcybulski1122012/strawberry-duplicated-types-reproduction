from django.db import models


class ModelA(models.Model):
    name = models.CharField(max_length=255)
    user = models.ForeignKey("User", models.CASCADE, related_name="model_as")
