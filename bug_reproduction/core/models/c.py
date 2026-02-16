from django.db import models


class ModelC(models.Model):
    user = models.ForeignKey("User", on_delete=models.CASCADE, related_name="model_cs")
    model_b = models.ForeignKey(
        "core.ModelB",
        on_delete=models.SET_NULL,
        related_name="model_cs",
        null=True,
        blank=True,
    )
