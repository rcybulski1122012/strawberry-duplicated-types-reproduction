from django.db import models


class ModelB(models.Model):
    name = models.CharField(max_length=255)
    coordinators = models.ManyToManyField(
        "User", related_name="model_bs"
    )
