from django.db import models
from django.utils.text import slugify

class Phone(models.Model):
    """
    Модель для хранения информации о телефоне.
    Поля:
        id — уникальный идентификатор из CSV
        name — название телефона
        price — цена в рублях
        image — URL изображения
        release_date — дата выхода
        lte_exists — поддержка LTE (True/False)
        slug — URL-дружественный вариант названия
    """
    id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.URLField()
    release_date = models.DateField()
    lte_exists = models.BooleanField()
    slug = models.SlugField(unique=True)

    def save(self, *args, **kwargs):
        """Автоматически генерирует slug из названия при сохранении."""
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name