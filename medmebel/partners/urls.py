from django.urls import path
from . import views

urlpatterns = [
    path('', views.partner_list, name='partner_list'),
    path('add/', views.partner_create, name='partner_create'),
    path('edit/<int:pk>/', views.partner_edit, name='partner_edit'),
    path('history/<int:pk>/', views.sales_history, name='sales_history'),
    path('material-demo/', views.material_demo, name='material_demo'),
    path('seed-demo/', views.seed_demo, name='seed_demo'),
]