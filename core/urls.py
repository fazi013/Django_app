from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('product/add/', views.product_form, name='product_add'),
    path('product/edit/<int:id>/', views.product_form, name='product_edit'),
]