import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from pizzeria.models import Category, MenuItem, Order
from decimal import Decimal

# Categories
cat1, _ = Category.objects.get_or_create(name='Піца М\'ясна', description='Різноманітні м\'ясні піци з найкращих інгредієнтів.')
cat2, _ = Category.objects.get_or_create(name='Піца Сирна', description='Для справжніх любителів сиру.')
cat3, _ = Category.objects.get_or_create(name='Напої', description='Освіжаючі напої.')
cat4, _ = Category.objects.get_or_create(name='Салати', description='Легкі та корисні салати.')
cat5, _ = Category.objects.get_or_create(name='Десерти', description='Солодке завершення обіду.')

# Menu Items
m1, _ = MenuItem.objects.get_or_create(name='Маргарита', category=cat2, defaults={'price': Decimal('150.00'), 'weight': 400})
m2, _ = MenuItem.objects.get_or_create(name='Пепероні', category=cat1, defaults={'price': Decimal('220.00'), 'weight': 450})
m3, _ = MenuItem.objects.get_or_create(name='Чотири Сири', category=cat2, defaults={'price': Decimal('250.00'), 'weight': 420})
m4, _ = MenuItem.objects.get_or_create(name='М\'ясна Делюкс', category=cat1, defaults={'price': Decimal('280.00'), 'weight': 500})
m5, _ = MenuItem.objects.get_or_create(name='Кока-Кола', category=cat3, defaults={'price': Decimal('40.00'), 'weight': 500})
m6, _ = MenuItem.objects.get_or_create(name='Цезар', category=cat4, defaults={'price': Decimal('180.00'), 'weight': 300, 'is_available': False})

# Orders
Order.objects.get_or_create(client='Іван Петренко', menu_item=m2, defaults={'quantity': 2, 'total_amount': Decimal('440.00')})
Order.objects.get_or_create(client='Олена Коваленко', menu_item=m1, defaults={'quantity': 1, 'total_amount': Decimal('150.00')})
Order.objects.get_or_create(client='Андрій Мельник', menu_item=m3, defaults={'quantity': 1, 'total_amount': Decimal('250.00')})
Order.objects.get_or_create(client='Марія Бойко', menu_item=m5, defaults={'quantity': 3, 'total_amount': Decimal('120.00')})
Order.objects.get_or_create(client='Іван Петренко', menu_item=m4, defaults={'quantity': 1, 'total_amount': Decimal('280.00')})

print("Database populated successfully!")
