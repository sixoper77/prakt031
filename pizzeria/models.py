from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name='Назва')
    description = models.TextField(blank=True, default='', verbose_name='Опис')

    class Meta:
        verbose_name = 'Категорія'
        verbose_name_plural = 'Категорії'
        ordering = ['name']

    def __str__(self):
        return self.name

class MenuItem(models.Model):
    name = models.CharField(max_length=200, verbose_name='Назва')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Ціна')
    weight = models.PositiveIntegerField(verbose_name='Вага (г)')
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='menu_items',
        verbose_name='Категорія'
    )
    is_available = models.BooleanField(default=True, verbose_name='В наявності')

    class Meta:
        verbose_name = 'Позиція меню'
        verbose_name_plural = 'Позиції меню'
        ordering = ['name']

    def __str__(self):
        return self.name

class Order(models.Model):
    date = models.DateTimeField(auto_now_add=True, verbose_name='Дата замовлення')
    client = models.CharField(max_length=150, verbose_name='Клієнт')
    menu_item = models.ForeignKey(
        MenuItem,
        on_delete=models.CASCADE,
        related_name='orders',
        verbose_name='Позиція меню'
    )
    quantity = models.PositiveIntegerField(default=1, verbose_name='Кількість')
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Сума')

    class Meta:
        verbose_name = 'Замовлення'
        verbose_name_plural = 'Замовлення'
        ordering = ['-date']

    def __str__(self):
        return f"Замовлення {self.id} від {self.client}"
