import csv
from django.core.management.base import BaseCommand
from phones.models import Phone


class Command(BaseCommand):
    """
    Команда для импорта данных о телефонах из CSV-файла в базу данных.
    Файл должен называться 'phones.csv' и находиться в корне проекта.
    Ожидаемые поля в CSV: id, name, price, image, release_date, lte_exists.
    Разделитель — точка с запятой (;).
    """

    def handle(self, *args, **options):
        with open('phones.csv', encoding='utf-8') as file:
            reader = csv.DictReader(file, delimiter=';')
            for row in reader:
                phone = Phone(
                    id=row['id'],
                    name=row['name'],
                    price=row['price'],
                    image=row['image'],
                    release_date=row['release_date'],
                    lte_exists=row['lte_exists'] == 'True',
                )
                phone.save()
        self.stdout.write(self.style.SUCCESS('Данные успешно загружены в базу.'))