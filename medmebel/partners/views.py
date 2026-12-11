from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from datetime import date
from .models import Partner, Sale, PartnerType, ProductType, Product, MaterialType, Manager
from .forms import PartnerForm
from .services import calculate_material


def partner_list(request):
    partners = Partner.objects.select_related('partner_type').all()
    return render(request, 'partners/partner_list.html', {'partners': partners})


def partner_create(request):
    if request.method == 'POST':
        form = PartnerForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Партнёр успешно добавлен')
            return redirect('partner_list')
        else:
            messages.error(request, 'Проверьте правильность заполнения полей')
    else:
        form = PartnerForm()
    return render(request, 'partners/partner_form.html', {'form': form, 'title': 'Добавление партнёра'})


def partner_edit(request, pk):
    partner = get_object_or_404(Partner, pk=pk)
    if request.method == 'POST':
        form = PartnerForm(request.POST, request.FILES, instance=partner)
        if form.is_valid():
            form.save()
            messages.success(request, 'Данные партнёра обновлены')
            return redirect('partner_list')
        else:
            messages.error(request, 'Проверьте правильность заполнения полей')
    else:
        form = PartnerForm(instance=partner)
    return render(request, 'partners/partner_form.html', {'form': form, 'title': 'Редактирование партнёра'})


def sales_history(request, pk):
    partner = get_object_or_404(Partner, pk=pk)
    sales = Sale.objects.filter(partner=partner).select_related('product')
    return render(request, 'partners/sales_history.html', {'partner': partner, 'sales': sales})


def material_demo(request):
    result = calculate_material(1, 1, 10, 2.5, 1.8)
    return render(request, 'partners/material_demo.html', {'result': result})


def seed_demo(request):
    try:
        pt1, _ = PartnerType.objects.get_or_create(name='Клиника', defaults={'coefficient': 1.0})
        pt2, _ = PartnerType.objects.get_or_create(name='Медицинский центр', defaults={'coefficient': 1.0})
        pt3, _ = PartnerType.objects.get_or_create(name='Дилер медицинского оборудования', defaults={'coefficient': 1.0})
        p1, _ = Partner.objects.get_or_create(inn='770000000001', defaults={
            'partner_type': pt1, 'name': 'ООО «Здоровье»', 'director_full_name': 'Иванов И.И.',
            'phone': '+7 223 322 22 32', 'email': 'zdorovie@mail.ru', 'rating': 10})
        p2, _ = Partner.objects.get_or_create(inn='770000000002', defaults={
            'partner_type': pt2, 'name': 'ООО «МедСервис»', 'director_full_name': 'Петров П.П.',
            'phone': '+7 223 322 22 33', 'email': 'medservis@mail.ru', 'rating': 7})
        p3, _ = Partner.objects.get_or_create(inn='770000000003', defaults={
            'partner_type': pt3, 'name': 'ООО «МедТех»', 'director_full_name': 'Сидоров С.С.',
            'phone': '+7 223 322 22 34', 'email': 'medtech@mail.ru', 'rating': 10})
        prt1, _ = ProductType.objects.get_or_create(name='Кровати медицинские', defaults={'coefficient': 1.2})
        prt2, _ = ProductType.objects.get_or_create(name='Кушетки', defaults={'coefficient': 1.1})
        prt3, _ = ProductType.objects.get_or_create(name='Шкафы медицинские', defaults={'coefficient': 1.3})
        prod1, _ = Product.objects.get_or_create(article='MED-001', defaults={
            'product_type': prt1, 'name': 'Кровать медицинская функциональная', 'min_partner_price': 35000})
        prod2, _ = Product.objects.get_or_create(article='MED-002', defaults={
            'product_type': prt2, 'name': 'Кушетка смотровая', 'min_partner_price': 12000})
        prod3, _ = Product.objects.get_or_create(article='MED-003', defaults={
            'product_type': prt3, 'name': 'Шкаф медицинский для инструментов', 'min_partner_price': 18000})
        if not Sale.objects.exists():
            Sale.objects.create(partner=p1, product=prod1, quantity=1200, sale_date=date(2024, 3, 12))
            Sale.objects.create(partner=p1, product=prod2, quantity=800, sale_date=date(2024, 4, 5))
            Sale.objects.create(partner=p1, product=prod3, quantity=3000, sale_date=date(2024, 5, 20))
            Sale.objects.create(partner=p2, product=prod2, quantity=1500, sale_date=date(2024, 5, 22))
            Sale.objects.create(partner=p3, product=prod1, quantity=52000, sale_date=date(2024, 6, 1))
        Manager.objects.get_or_create(full_name='Смирнова А.А.')
        messages.success(request, 'Демо-данные успешно добавлены!')
    except Exception as e:
        messages.error(request, f'Ошибка: {e}')
    return redirect('partner_list')