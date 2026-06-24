from django.db import models

class Product(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    image_url = models.URLField(verbose_name="Ссылка на картинку", blank=True, null=True)

    def __str__(self):
        return self.title