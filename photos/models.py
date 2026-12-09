from django.db import models


class Product(models.Model):
    name = models.CharField("Saman ko naam", max_length=100)
    image = models.ImageField("Photo", upload_to="products/")
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created"]

    def __str__(self):
        return self.name