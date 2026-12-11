from django.db import models
from django.db.models.signals import post_migrate
from django.dispatch import receiver


class PartnerType(models.Model):
    name = models.CharField('Наименование', max_length=100, unique=True)
    coefficient = models.DecimalField('Коэффициент', max_digits=10, decimal_places=4, default=1)

    class Meta:
        verbose_name = 'Тип партнёра'
        verbose_name_plural = 'Типы партнёров'

    def __str__(self):
        return self.name


class Partner(models.Model):
    partner_type = models.ForeignKey(PartnerType, on_delete=models.PROTECT, verbose_name='Тип партнёра')
    name = models.CharField('Наименование', max_length=200)
    legal_address = models.CharField('Юридический адрес', max_length=300, blank=True)
    inn = models.CharField('ИНН', max_length=12, unique=True)
    director_full_name = models.CharField('ФИО директора', max_length=200, blank=True)
    phone = models.CharField('Телефон', max_length=20, blank=True)
    email = models.EmailField('Email', blank=True)
    logo = models.ImageField('Логотип', upload_to='logos/', blank=True, null=True)
    rating = models.PositiveIntegerField('Рейтинг', default=0)

    class Meta:
        verbose_name = 'Партнёр'
        verbose_name_plural = 'Партнёры'

    def __str__(self):
        return f'{self.partner_type} | {self.name}'

    def total_sold(self):
        return self.sale_set.aggregate(total=models.Sum('quantity'))['total'] or 0

    def discount(self):
        from .services import calculate_discount
        return calculate_discount(self.total_sold())


class ProductType(models.Model):
    name = models.CharField('Наименование', max_length=100, unique=True)
    coefficient = models.DecimalField('Коэффициент', max_digits=10, decimal_places=4, default=1)

    class Meta:
        verbose_name = 'Тип продукции'
        verbose_name_plural = 'Типы продукции'

    def __str__(self):
        return self.name


class Product(models.Model):
    product_type = models.ForeignKey(ProductType, on_delete=models.PROTECT, verbose_name='Тип продукции')
    article = models.CharField('Артикул', max_length=50, unique=True)
    name = models.CharField('Наименование', max_length=200)
    min_partner_price = models.DecimalField('Минимальная стоимость для партнёра', max_digits=12, decimal_places=2, default=0)

    class Meta:
        verbose_name = 'Продукция'
        verbose_name_plural = 'Продукция'

    def __str__(self):
        return f'{self.article} {self.name}'


class MaterialType(models.Model):
    name = models.CharField('Наименование', max_length=100, unique=True)
    defect_percent = models.DecimalField('Процент брака', max_digits=5, decimal_places=2, default=0)

    class Meta:
        verbose_name = 'Тип материала'
        verbose_name_plural = 'Типы материалов'

    def __str__(self):
        return self.name


class Sale(models.Model):
    partner = models.ForeignKey(Partner, on_delete=models.CASCADE, verbose_name='Партнёр')
    product = models.ForeignKey(Product, on_delete=models.PROTECT, verbose_name='Продукция')
    quantity = models.PositiveIntegerField('Количество')
    sale_date = models.DateField('Дата продажи')

    class Meta:
        verbose_name = 'Реализация продукции'
        verbose_name_plural = 'Реализация продукции'

    def __str__(self):
        return f'{self.partner.name} — {self.product.name} — {self.quantity}'


class Manager(models.Model):
    full_name = models.CharField('ФИО', max_length=200)

    class Meta:
        verbose_name = 'Менеджер'
        verbose_name_plural = 'Менеджеры'

    def __str__(self):
        return self.full_name


class RatingHistory(models.Model):
    partner = models.ForeignKey(Partner, on_delete=models.CASCADE, verbose_name='Партнёр')
    manager = models.ForeignKey(Manager, on_delete=models.PROTECT, verbose_name='Менеджер')
    old_rating = models.PositiveIntegerField('Прежний рейтинг')
    new_rating = models.PositiveIntegerField('Новый рейтинг')
    change_date = models.DateTimeField('Дата изменения', auto_now_add=True)

    class Meta:
        verbose_name = 'История рейтинга'
        verbose_name_plural = 'История рейтинга'


@receiver(post_migrate)
def create_default_references(sender, **kwargs):
    if sender.name != 'partners':
        return
    for name in ['Клиника', 'Медицинский центр', 'Больница',
                 'Дилер медицинского оборудования', 'Интернет-магазин медтехники',
                 'Компания по оснащению лечебных учреждений']:
        PartnerType.objects.get_or_create(name=name, defaults={'coefficient': 1.0})
    for name, coef in [('Кровати медицинские', 1.2), ('Кушетки', 1.1), ('Шкафы медицинские', 1.3),
                       ('Столы лабораторные', 1.15), ('Тележки для расходных материалов', 1.05),
                       ('Кресла процедурные', 1.1)]:
        ProductType.objects.get_or_create(name=name, defaults={'coefficient': coef})
    for name, defect in [('Медицинская сталь', 2.5), ('Антибактериальное покрытие', 1.0),
                         ('Гипоаллергенная ткань', 3.0), ('Пластик медицинского назначения', 1.5),
                         ('Крепёж', 0.5), ('Колёсные опоры', 1.0)]:
        MaterialType.objects.get_or_create(name=name, defaults={'defect_percent': defect})