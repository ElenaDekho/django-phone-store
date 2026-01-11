from django.shortcuts import render, get_object_or_404
from .models import Phone


def show_catalog(request):
    """
    Отображает каталог всех телефонов.
    Поддерживает сортировку через GET-параметр 'sort':
        - 'name' — по названию (A–Z)
        - 'min_price' — по возрастанию цены
        - 'max_price' — по убыванию цены
    """
    phones = Phone.objects.all()

    sort = request.GET.get('sort')
    if sort == 'name':
        phones = phones.order_by('name')
    elif sort == 'min_price':
        phones = phones.order_by('price')
    elif sort == 'max_price':
        phones = phones.order_by('-price')

    context = {
        'phones': phones
    }
    return render(request, 'catalog.html', context)


def show_product(request, slug):
    """
    Отображает детальную страницу телефона по его slug.
    Возвращает ошибку 404, если телефон не найден.
    """
    phone = get_object_or_404(Phone, slug=slug)
    context = {
        'phone': phone
    }
    return render(request, 'product.html', context)