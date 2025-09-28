from django.db import models

class CarCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Car(models.Model):
    category = models.ForeignKey(CarCategory, on_delete=models.CASCADE, related_name="cars")
    name = models.CharField(max_length=200)
    brand = models.CharField(max_length=100)
    model_year = models.IntegerField()
    price_per_day = models.DecimalField(max_digits=10, decimal_places=2)
    available = models.BooleanField(default=True)
    image = models.ImageField(upload_to="car_images/", blank=True, null=True)

    def __str__(self):
        return f"{self.brand} {self.name} ({self.model_year})"
